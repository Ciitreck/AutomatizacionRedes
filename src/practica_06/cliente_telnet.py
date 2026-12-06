# Práctica 6 - Cliente Telnet que usan los tres scripts
#
# telnetlib se quitó de Python en la versión 3.13, así que aquí se implementa
# lo necesario con socket (biblioteca estándar): funciona en cualquier Python 3
# y no hay que instalar nada.
#
# AVISO: Telnet no cifra nada. Úsalo solo en la topología aislada del
# laboratorio. Las contraseñas se piden al ejecutar; no se guardan aquí.

import getpass
import re
import socket
import sys
import time

# Bytes especiales del protocolo Telnet (RFC 854)
IAC, DONT, DO, WONT, WILL, SB, SE = 255, 254, 253, 252, 251, 250, 240
ECHO, SUPPRESS_GO_AHEAD = 1, 3

# Prompt al final de lo recibido: CLI del router ("R1# ", "R1(config-if)# ")
# o shell de Linux ("R1:~$ ")
PROMPT = r"(?:^|\n)[\w.-]+(?:(?:\([\w-]+\))?#|:[^\n]*\$) $"


class ErrorTelnet(Exception):
    """Problema de conexión, de acceso o de un comando rechazado."""


class ClienteTelnet:
    def __init__(self, host, puerto=23, espera=10):
        self.host = host
        self.espera = espera
        self.pendiente = b""  # bytes Telnet que llegaron incompletos
        self.texto = ""       # texto recibido que todavía no se ha usado
        try:
            self.sock = socket.create_connection((host, puerto), timeout=espera)
        except OSError as error:
            raise ErrorTelnet("No se pudo conectar a {}: {}".format(host, error))

    # "with ClienteTelnet(...) as router:" cierra la conexión aunque haya errores
    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.sock.close()

    def _procesar(self, datos):
        """Separa el texto de las órdenes Telnet y responde a la negociación."""
        datos = self.pendiente + datos
        self.pendiente = b""
        texto = bytearray()
        i = 0
        while i < len(datos):
            if datos[i] != IAC:
                texto.append(datos[i])
                i += 1
                continue
            orden = datos[i + 1] if i + 1 < len(datos) else None
            if orden == SB:
                fin = datos.find(bytes([IAC, SE]), i)
                completo, siguiente = fin != -1, fin + 2
            elif orden in (DO, DONT, WILL, WONT):
                completo, siguiente = i + 2 < len(datos), i + 3
            else:
                completo, siguiente = orden is not None, i + 2
            if not completo:
                self.pendiente = datos[i:]
                break
            if orden == IAC:
                texto.append(IAC)
            elif orden == DO:
                self.sock.sendall(bytes([IAC, WONT, datos[i + 2]]))
            elif orden == WILL:
                acepta = datos[i + 2] in (ECHO, SUPPRESS_GO_AHEAD)
                self.sock.sendall(bytes([IAC, DO if acepta else DONT, datos[i + 2]]))
            i = siguiente
        # Se quitan retornos de carro y códigos de control de la terminal
        limpio = texto.decode("ascii", errors="replace").replace("\r", "").replace("\0", "")
        self.texto += re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", limpio)

    def leer_hasta(self, patron):
        """Lee hasta encontrar el patrón y devuelve todo lo recibido."""
        limite = time.monotonic() + self.espera
        while True:
            encontrado = re.search(patron, self.texto)
            if encontrado:
                salida = self.texto[:encontrado.end()]
                self.texto = self.texto[encontrado.end():]
                return salida
            restante = limite - time.monotonic()
            if restante <= 0:
                raise ErrorTelnet("{} no respondió a tiempo".format(self.host))
            self.sock.settimeout(restante)
            try:
                datos = self.sock.recv(4096)
            except socket.timeout:
                continue
            except OSError as error:
                raise ErrorTelnet("Se perdió la conexión: {}".format(error))
            if not datos:
                raise ErrorTelnet("{} cerró la conexión".format(self.host))
            self._procesar(datos)

    def enviar(self, linea):
        self.sock.sendall(linea.encode("utf-8") + b"\r\n")

    def iniciar_sesion(self, usuario, contrasena):
        """Entra al router y devuelve su prompt."""
        self.leer_hasta(r"login: $")
        self.enviar(usuario)
        self.leer_hasta(r"Password: $")
        self.enviar(contrasena)
        respuesta = self.leer_hasta(PROMPT + r"|Login incorrect")
        if "Login incorrect" in respuesta:
            raise ErrorTelnet("Usuario o contraseña incorrectos en " + self.host)
        return respuesta.split("\n")[-1]

    def comando(self, linea):
        """Envía un comando, espera el prompt y devuelve la respuesta."""
        self.enviar(linea)
        respuesta = self.leer_hasta(PROMPT)
        # FRR marca los comandos rechazados con una línea que empieza con "%"
        if re.search(r"^% ", respuesta, re.MULTILINE):
            raise ErrorTelnet("El router rechazó '{}':\n{}".format(linea, respuesta))
        return respuesta


def automatizar(host, usuario, contrasena, comandos):
    """Se conecta, entra, envía los comandos, muestra las respuestas y cierra."""
    print("\n=== Conectando por Telnet a {} ===".format(host))
    with ClienteTelnet(host) as router:
        print(router.iniciar_sesion(usuario, contrasena), end="", flush=True)
        for comando in comandos:
            print(router.comando(comando), end="", flush=True)
        router.enviar("exit")
    print("\n=== Conexión con {} cerrada ===".format(host))


def ejecutar(equipos):
    """Automatiza cada equipo de un diccionario {IP: lista de comandos}."""
    usuario = input("Usuario Telnet: ")
    contrasena = getpass.getpass("Contraseña: ")
    try:
        for host, comandos in equipos.items():
            automatizar(host, usuario, contrasena, comandos)
    except ErrorTelnet as error:
        sys.exit("\nERROR: {}".format(error))
