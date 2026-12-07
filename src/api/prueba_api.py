"""Prueba temporal de la API: envía solicitudes HTTP y muestra las respuestas.

Primero hay que iniciar la API en otra terminal:
    python src/api/app.py

Después, desde la raíz del repositorio:
    python src/api/prueba_api.py consultar
    python src/api/prueba_api.py crear
    python src/api/prueba_api.py actualizar
    python src/api/prueba_api.py eliminar
"""

import json
import sys
import urllib.error
import urllib.request

URL_BASE = "http://127.0.0.1:5000"


def solicitud(metodo, ruta, datos=None, compacto=False):
    """Envía una solicitud a la API y muestra el código y la respuesta.

    Con compacto=True, una lista de dispositivos se muestra en una línea
    por dispositivo.
    """
    cuerpo = None
    encabezados = {}
    if datos is not None:
        cuerpo = json.dumps(datos).encode("utf-8")
        encabezados["Content-Type"] = "application/json"

    peticion = urllib.request.Request(
        URL_BASE + ruta, data=cuerpo, headers=encabezados, method=metodo
    )
    try:
        with urllib.request.urlopen(peticion) as respuesta:
            codigo = respuesta.status
            contenido = json.loads(respuesta.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        codigo = error.code
        contenido = json.loads(error.read().decode("utf-8"))

    print(f"\n>>> {metodo} {ruta}")
    if datos is not None:
        print(f"Datos enviados: {json.dumps(datos, ensure_ascii=False)}")
    print(f"Código HTTP: {codigo}")
    if compacto and isinstance(contenido, list):
        for dispositivo in contenido:
            print(json.dumps(dispositivo, ensure_ascii=False))
    else:
        print(json.dumps(contenido, indent=2, ensure_ascii=False))
    return codigo, contenido


ROUTER_R3 = {
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Activo",
}


def consultar():
    solicitud("GET", "/api/dispositivos/1")
    solicitud("GET", "/api/dispositivos/99")


def crear():
    solicitud("POST", "/api/dispositivos", ROUTER_R3)
    solicitud("POST", "/api/dispositivos", {"nombre": "Router-R4"})
    solicitud("POST", "/api/dispositivos", {**ROUTER_R3, "ip": "  "})


def actualizar():
    _, lista = solicitud("GET", "/api/dispositivos", compacto=True)
    identificador = next(d["id"] for d in lista if d["nombre"] == "Router-R3")
    ruta = f"/api/dispositivos/{identificador}"
    solicitud("PUT", ruta, {**ROUTER_R3, "estado": "Inactivo"})
    solicitud("GET", ruta)
    solicitud("PUT", "/api/dispositivos/99", {**ROUTER_R3, "estado": "Inactivo"})
    solicitud("PUT", ruta, {"nombre": "Router-R3", "tipo": "Router"})


def eliminar():
    _, creado = solicitud("POST", "/api/dispositivos", {
        "nombre": "Switch-Temporal",
        "tipo": "Switch",
        "ip": "192.168.1.6",
        "estado": "Activo",
    })
    identificador = creado["dispositivo"]["id"]
    solicitud("DELETE", f"/api/dispositivos/{identificador}")
    solicitud("GET", "/api/dispositivos", compacto=True)
    solicitud("DELETE", f"/api/dispositivos/{identificador}")


PRUEBAS = {
    "consultar": consultar,
    "crear": crear,
    "actualizar": actualizar,
    "eliminar": eliminar,
}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in PRUEBAS:
        print("Uso: python src/api/prueba_api.py " + "|".join(PRUEBAS))
        sys.exit(1)
    PRUEBAS[sys.argv[1]]()
