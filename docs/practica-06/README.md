# Práctica 06 — Más scripts en Python para la automatización de redes

| Campo | Detalle |
|-------|---------|
| **Asignatura** | Automatización de Infraestructura Digital I |
| **Profesor** | Victor Alejandro Galvan Guerra |
| **Práctica** | 6 de 12 |
| **Grupo** | 3IRI3V |
| **Fecha de la guía** | 24 de noviembre de 2026 |
| **Fecha de ejecución** | 30 de noviembre de 2026 |
| **Duración** | 3 horas |
| **Equipo** | Carlos Martín Cobos Hernández, Erik Osiel Camarillo Espinoza y José Emilio Montes Villarreal |

## Objetivo

Construir tres topologías en GNS3 y automatizar cada una con un script de Python que se conecta por **Telnet**, envía configuración, muestra la respuesta del router y cierra la conexión.

## Entorno

Es el mismo de la [Práctica 5](../practica-05/README.md): servidor GNS3 2.2.61 en Ubuntu (WSL2) y routers **FRRouting 10.4.1**, porque no contamos con la imagen Cisco IOSv. Las PC son contenedores Alpine Linux (imagen de FRR, sin los servicios de enrutamiento) porque VPCS no está instalado en el servidor; en el dibujo usan el ícono de VPCS.

| Cambio respecto a la Práctica 5 | Motivo |
|---|---|
| Los scripts corren en Ubuntu (WSL), no en el NAC | WSL es la puerta de enlace de la NAT Cloud (192.168.122.1), así que llega directo a los routers y los scripts se pueden lanzar desde la terminal de VS Code |
| Cliente Telnet propio en lugar de `telnetlib` | Tanto Ubuntu (Python 3.14.4) como Windows (3.14.3) ya no traen `telnetlib` ([PEP 594](https://peps.python.org/pep-0594/)) |
| Se espera el prompt después de **cada** comando | En la Práctica 5 se mandaban todos de golpe; ahora se detecta cuál falla |

## Estructura

```
src/practica_06/
├── cliente_telnet.py          ← conexión, acceso, envío, lectura y cierre
├── topologia_1_routers.py
├── topologia_2_lan.py
└── topologia_3_dos_redes.py
docs/practica-06/
├── README.md
├── AdID1_P06.docx             ← guía de la práctica llena
└── evidencias/
    ├── topologia-1/
    ├── topologia-2/
    ├── topologia-3/
    └── errores/
```

## Topologías

En las tres, `eth0` del router es la interfaz de administración (por ahí entra Telnet) y se configuró a mano. Lo demás lo configura el script.

### Topología 1. Comunicación entre dos routers

| Equipo | Interfaz | Dirección | Conectado a | Asignada por |
|---|---|---|---|---|
| R1 | eth0 | 192.168.122.71/24 | SW-Admin e1 | Manual |
| R1 | eth1 | 10.0.12.1/30 | R2 eth1 | Script |
| R2 | eth0 | 192.168.122.72/24 | SW-Admin e2 | Manual |
| R2 | eth1 | 10.0.12.2/30 | R1 eth1 | Script |

![Topología 1](evidencias/topologia-1/01-topologia.png)

### Topología 2. Red LAN

| Equipo | Interfaz | Dirección | Conectado a | Asignada por |
|---|---|---|---|---|
| R1 | eth0 | 192.168.122.73/24 | NAT1 | Manual |
| R1 | eth1 | 192.168.10.1/24 | SW-LAN e0 | Script |
| PC1 | eth0 | 192.168.10.10/24 | SW-LAN e1 | Manual |
| PC2 | eth0 | 192.168.10.11/24 | SW-LAN e2 | Manual |

![Topología 2](evidencias/topologia-2/01-topologia.png)

### Topología 3. Interconexión de dos redes

| Equipo | Interfaz | Dirección | Conectado a | Asignada por |
|---|---|---|---|---|
| R1 | eth0 | 192.168.122.74/24 | NAT1 | Manual |
| R1 | eth1 | 192.168.20.1/24 (LAN A) | SW-A e0 | Script |
| R1 | eth2 | 192.168.30.1/24 (LAN B) | SW-B e0 | Script |
| PC1 | eth0 | 192.168.20.10/24 | SW-A e1 | Manual |
| PC2 | eth0 | 192.168.30.10/24 | SW-B e1 | Manual |

![Topología 3](evidencias/topologia-3/01-topologia.png)

## Función de cada script

| Script | Se conecta a | Configura | Consulta |
|---|---|---|---|
| [`topologia_1_routers.py`](../../src/practica_06/topologia_1_routers.py) | R1 y R2 (recorre un diccionario) | Nombre, descripción e IP de eth1 | `show interface brief`, `show interface description` |
| [`topologia_2_lan.py`](../../src/practica_06/topologia_2_lan.py) | R1 | Descripción e IP de la interfaz LAN | `show interface eth1`, `show running-config` |
| [`topologia_3_dos_redes.py`](../../src/practica_06/topologia_3_dos_redes.py) | R1 | `ip forwarding` y las interfaces de las dos LAN | `show interface brief`, `show ip forwarding`, `show ip route` |

Los tres usan [`cliente_telnet.py`](../../src/practica_06/cliente_telnet.py), que hace las operaciones que pide la guía:

| Operación | Dónde |
|---|---|
| Identificar la IP del equipo | `HOST` / `ROUTERS` en cada script |
| Establecer la conexión Telnet | `ClienteTelnet.__init__` (`socket.create_connection`) |
| Gestionar las credenciales | `ejecutar` las pide (`input` / `getpass`) e `iniciar_sesion` las envía |
| Enviar comandos y recibir la respuesta | `comando` y `leer_hasta` |
| Mostrar la respuesta | `automatizar` |
| Cerrar la conexión | `exit` y el bloque `with`, que cierra aunque haya un error |

## Procedimiento de ejecución

1. Abrir en GNS3 el proyecto (`P06-Topologia1-Routers`, `P06-Topologia2-LAN` o `P06-Topologia3-DosRedes`) e iniciar los nodos.
2. Comprobar la conectividad, por ejemplo `wsl ping -c 2 192.168.122.71`.
3. Desde la raíz del repositorio, en la terminal de VS Code:

```powershell
wsl python3 src/practica_06/topologia_1_routers.py
wsl python3 src/practica_06/topologia_2_lan.py
wsl python3 src/practica_06/topologia_3_dos_redes.py
```

4. Escribir el usuario y la contraseña de laboratorio (no están en el repositorio).
5. Comprobar el resultado en la consola del router o de las PC.

**Preparación del usuario Telnet.** Es un usuario de Linux del router, miembro del grupo `frrvty`. En las topologías 2 y 3 su shell es `vtysh` (entra directo a `R1#`). En la topología 1 su shell es `/bin/sh` y además pertenece al grupo `frr`, para poder guardar el nombre del router (ver [Problemas](#problemas-y-soluciones)).

## Evidencias

> Las capturas "VS Code" son de la terminal de Visual Studio Code, recortadas. Las demás imágenes de consola son la salida real de cada terminal convertida a imagen. No muestran contraseñas. Las capturas de topología son de la interfaz web de GNS3.

### Topología 1

**Prueba manual de los comandos** (se deshizo después):
![Prueba manual](evidencias/topologia-1/02-manual.png)

**Antes del script:**
![Antes](evidencias/topologia-1/03-antes.png)

**Conectividad:**
![Conectividad](evidencias/topologia-1/04-conectividad.png)

**Ejecución y respuesta de los routers:**
![Ejecución](evidencias/topologia-1/05-ejecucion.png)

**Comprobación en R1 y R2**, después de reiniciarlos: conservan nombre e IP, y R1 alcanza a R2.
![R1](evidencias/topologia-1/06-r1.png)
![R2](evidencias/topologia-1/07-r2.png)

**VS Code:** el mismo script ejecutado desde la terminal de Visual Studio Code.
![VS Code R1](evidencias/topologia-1/08-vscode-r1.png)
![VS Code R2](evidencias/topologia-1/09-vscode-r2.png)

### Topología 2

**Prueba manual de los comandos** (se deshizo después):
![Prueba manual](evidencias/topologia-2/02-manual.png)

**Antes del script:** PC1 no alcanza su puerta de enlace.
![Antes](evidencias/topologia-2/03-antes.png)

**Conectividad:**
![Conectividad](evidencias/topologia-2/04-conectividad.png)

**Ejecución y respuesta del router:**
![Ejecución](evidencias/topologia-2/05-ejecucion.png)

**Comprobación:** R1 tiene la IP de la LAN y PC1 alcanza la puerta de enlace y a PC2.
![R1](evidencias/topologia-2/06-r1.png)
![PC1](evidencias/topologia-2/07-pc1.png)

**VS Code:** el mismo script ejecutado desde la terminal de Visual Studio Code.
![VS Code](evidencias/topologia-2/08-vscode.png)

### Topología 3

**Prueba manual de los comandos** (se deshizo después):
![Prueba manual](evidencias/topologia-3/02-manual.png)

**Antes del script:** PC1 no alcanza a PC2.
![Antes](evidencias/topologia-3/03-antes.png)

**Conectividad:**
![Conectividad](evidencias/topologia-3/04-conectividad.png)

**Ejecución y respuesta del router:**
![Ejecución](evidencias/topologia-3/05-ejecucion.png)

**Comprobación:** las dos LAN aparecen como rutas conectadas (`C`) y `traceroute` muestra que el tráfico de PC1 a PC2 pasa por R1.
![R1](evidencias/topologia-3/06-r1.png)
![PC1](evidencias/topologia-3/07-pc1.png)

**VS Code:** el mismo script ejecutado desde la terminal de Visual Studio Code.
![VS Code](evidencias/topologia-3/08-vscode.png)

### Manejo de errores

Contraseña incorrecta, IP sin equipo y comando inválido: el script explica el error y termina con código 1.

![Contraseña](evidencias/errores/01-password.png)
![IP sin equipo](evidencias/errores/02-host.png)
![Comando inválido](evidencias/errores/03-comando.png)

## Tabla de pruebas

| # | Prueba | Resultado obtenido |
|---|---|---|
| 1 | Ping a los cuatro routers | 2 de 2 respuestas en cada uno |
| 2 | Ejecutar los tres scripts | Código de salida 0 |
| 3 | T1: R1 → R2 (10.0.12.2) | 6 de 6 respuestas |
| 4 | T1: nombre e IP tras reiniciar los routers | Se conservan |
| 5 | T2: PC1 → 192.168.10.1 antes / después | 0 de 2 / 4 de 4 |
| 6 | T2: PC1 → PC2 | 4 de 4 respuestas |
| 7 | T3: PC1 → PC2 (otra red) antes / después | 0 de 2 / 4 de 4 |
| 8 | T3: traceroute PC1 → PC2 | 2 saltos: 192.168.20.1 y 192.168.30.10 |
| 9 | Repetir los tres scripts | Código de salida 0 |
| 10 | Contraseña, IP y comando incorrectos | Mensaje de error claro y código 1 |

## Problemas y soluciones

| Problema | Causa | Solución |
|---|---|---|
| No existe `telnetlib` | Se retiró en Python 3.13 | Cliente Telnet con `socket`, sin instalar nada |
| El script de la topología 1 terminaba bien, pero al abrir otra sesión el router se seguía llamando `R1` | En FRR, `hostname` solo cambia la sesión de `vtysh`; `write memory` no escribe `vtysh.conf` (lo avisa con *"this version of vtysh never writes vtysh.conf"*) | El script escribe el nombre en `/etc/frr/vtysh.conf` y después abre `vtysh`. Se comprobó reiniciando los routers |
| GNS3 no abría los proyectos: *"NAT interface virbr0 is missing"* | Tras reiniciar WSL, la red `default` de libvirt quedó inactiva | `virsh -c qemu:///system net-start default` |
| Los nodos se apagaban solos | WSL se apaga cuando no hay ninguna terminal abierta | Mantener una terminal de WSL abierta durante la práctica |
| El contenedor de R1 (T1) se detuvo (código 130) al escribir `exit` en su consola | No se identificó con certeza | Se inició de nuevo el nodo. Para abrir una sesión nueva, conviene reiniciar el nodo desde GNS3 |
| En VS Code, el script de la topología 3 rechazó el acceso | Se escribió el usuario `automatizacion` en lugar de `automatiza` | Se ejecutó de nuevo con el usuario correcto y terminó sin errores |
| El servidor no tiene VPCS | No está instalado en Ubuntu | PC con contenedores Alpine Linux |

Evidencia del primer intento de la topología 1, en el que el nombre no se guardó:

![Nombre no guardado](evidencias/errores/04-hostname.png)

## Conclusiones del equipo

> **Borrador:** el equipo debe revisarlas y ajustarlas con su experiencia antes de entregar.

**¿Qué tareas de automatización realizaron en cada topología?**
En la primera configuramos el nombre, la descripción y la IP del enlace en dos routers con un solo script. En la segunda configuramos la interfaz LAN que sirve de puerta de enlace a las PC. En la tercera activamos el reenvío y configuramos las dos interfaces que unen las redes. En todas consultamos el resultado desde el mismo script.

**¿Qué diferencias encontraron al automatizar dispositivos en escenarios de red distintos?**
La conexión es siempre la misma, por eso quedó en un solo archivo; lo que cambia son los datos y los comandos. También cambia cómo se comprueba: en la primera basta un ping entre routers, en la segunda hay que probar desde las PC y en la tercera hay que revisar la tabla de rutas y el camino entre redes.

**¿Qué dificultades tuvieron al establecer las conexiones Telnet?**
`telnetlib` ya no existe en Python 3.14, así que hubo que responder la negociación de Telnet con `socket`. También hubo que reconocer varios prompts (`R1#`, `R1(config-if)#` y `R1:/$`) para saber cuándo enviar el siguiente comando.

**¿Cómo comprobaron que los scripts realizaron correctamente las operaciones?**
Comparamos el antes y el después en la consola de cada equipo, con `show`, `ping` y `traceroute`, y reiniciamos los routers de la topología 1. Esto fue importante: el primer script terminó sin errores, pero el nombre no se había guardado, y solo lo descubrimos al revisar directamente en el router.

**¿Qué ventajas representa automatizar tareas de configuración mediante Python?**
Los mismos comandos se envían en el mismo orden y sin errores de dedo, se pueden repetir, se aplican a varios equipos y quedan guardados en Git. Además, el script se detiene y avisa si el router rechaza un comando.

**¿Qué mejoras podrían incorporar a sus scripts en futuras actividades?**
Cambiar Telnet por SSH con Netmiko, leer los equipos de un archivo, guardar un respaldo antes de cambiar la configuración y hacer que el script compruebe por sí mismo el resultado.

## Bibliografía

- Guía de la Práctica 6 de Automatización de Infraestructura Digital I.
- Python Software Foundation. *Documentación oficial de Python: socket*. https://docs.python.org/3/library/socket.html
- Python Software Foundation. *PEP 594 – Removing dead batteries from the standard library*. https://peps.python.org/pep-0594/
- Postel, J. y Reynolds, J. *RFC 854: Telnet Protocol Specification*. https://www.rfc-editor.org/rfc/rfc854
- FRRouting Project. *FRR User Manual: VTY shell*. https://docs.frrouting.org/en/latest/vtysh.html
- GNS3. *Documentación oficial*. https://docs.gns3.com/
- [Práctica 5](../practica-05/README.md) del repositorio.
