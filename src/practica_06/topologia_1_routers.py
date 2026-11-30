# Práctica 6 - Topología 1: comunicación entre dos routers
#
# Configura el nombre y la interfaz del enlace (eth1) de los dos routers y
# consulta el estado de sus interfaces.
#
#     python3 src/practica_06/topologia_1_routers.py

from cliente_telnet import ejecutar

# IP de administración -> datos de cada router (diccionarios, como en la Práctica 3)
ROUTERS = {
    "192.168.122.71": {"nombre": "R1-NORTE", "ip": "10.0.12.1/30", "vecino": "R2-SUR"},
    "192.168.122.72": {"nombre": "R2-SUR", "ip": "10.0.12.2/30", "vecino": "R1-NORTE"},
}


# En FRR el comando "hostname" solo dura lo que dura la sesión. Para que el nombre
# quede guardado se escribe en este archivo, que vtysh (la CLI) lee al abrirse.
VTYSH_CONF = "/etc/frr/vtysh.conf"


def comandos(router):
    return [
        # En esta topología el usuario Telnet entra a la shell de Linux del router
        "echo service integrated-vtysh-config > " + VTYSH_CONF,
        "echo hostname " + router["nombre"] + " >> " + VTYSH_CONF,
        "vtysh",
        "terminal length 0",
        "configure terminal",
        "interface eth1",
        "description Enlace hacia " + router["vecino"],
        "ip address " + router["ip"],
        "no shutdown",
        "end",
        "write memory",
        # Consulta del estado
        "show interface brief",
        "show interface description",
        "exit",
    ]


if __name__ == "__main__":
    ejecutar({host: comandos(router) for host, router in ROUTERS.items()})
