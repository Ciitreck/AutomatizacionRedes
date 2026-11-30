# Práctica 6 - Topología 2: red LAN
#
# Configura la interfaz LAN del router (eth1), que es la puerta de enlace de
# las PC, y consulta la configuración.
#
#     python3 src/practica_06/topologia_2_lan.py

from cliente_telnet import ejecutar

HOST = "192.168.122.73"  # IP de administración del router

COMANDOS = [
    "terminal length 0",
    "configure terminal",
    "interface eth1",
    "description LAN de usuarios",
    "ip address 192.168.10.1/24",
    "no shutdown",
    "end",
    "write memory",
    # Consulta de la configuración
    "show interface eth1",
    "show running-config",
]

if __name__ == "__main__":
    ejecutar({HOST: COMANDOS})
