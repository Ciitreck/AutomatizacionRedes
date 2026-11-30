# Práctica 6 - Topología 3: interconexión de dos redes
#
# Configura las dos interfaces LAN del router, activa el reenvío de paquetes
# y consulta las interfaces y la tabla de rutas.
#
#     python3 src/practica_06/topologia_3_dos_redes.py

from cliente_telnet import ejecutar

HOST = "192.168.122.74"  # IP de administración del router

REDES = [
    {"interfaz": "eth1", "ip": "192.168.20.1/24", "descripcion": "LAN A"},
    {"interfaz": "eth2", "ip": "192.168.30.1/24", "descripcion": "LAN B"},
]

COMANDOS = ["terminal length 0", "configure terminal", "ip forwarding"]
for red in REDES:
    COMANDOS += [
        "interface " + red["interfaz"],
        "description " + red["descripcion"],
        "ip address " + red["ip"],
        "no shutdown",
        "exit",
    ]
COMANDOS += [
    "end",
    "write memory",
    # Consulta de interfaces y tabla de rutas
    "show interface brief",
    "show ip forwarding",
    "show ip route",
]

if __name__ == "__main__":
    ejecutar({HOST: COMANDOS})
