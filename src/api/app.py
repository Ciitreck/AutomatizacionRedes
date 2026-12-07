"""API REST con Flask para administrar los dispositivos de red.

Ejecutar desde la raíz del repositorio:
    python src/api/app.py
"""

import json
from pathlib import Path

from flask import Flask, jsonify, request

app = Flask(__name__)

# Localizar el archivo dispositivos.json
RUTA_DATOS = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "dispositivos.json"
)

CAMPOS_OBLIGATORIOS = ["nombre", "tipo", "ip", "estado"]


def cargar_dispositivos():
    """Lee los dispositivos almacenados en JSON."""
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_dispositivos(dispositivos):
    """Guarda los cambios en el archivo JSON."""
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(
            dispositivos,
            archivo,
            indent=4,
            ensure_ascii=False
        )


def validar_datos(datos):
    """Devuelve un mensaje de error si los datos no son válidos, o None."""
    if not isinstance(datos, dict):
        return "Se requiere un objeto JSON válido"
    for campo in CAMPOS_OBLIGATORIOS:
        if campo not in datos:
            return f"Falta el campo obligatorio: {campo}"
        if not isinstance(datos[campo], str) or not datos[campo].strip():
            return f"El campo {campo} no puede estar vacío"
    return None


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando"
    })


# READ: consultar todos los dispositivos
@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200


# READ: consultar un dispositivo por identificador
@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            return jsonify(dispositivo), 200
    return jsonify({
        "error": "Dispositivo no encontrado"
    }), 404


# CREATE: registrar un nuevo dispositivo
@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    nuevo = request.get_json(silent=True)
    error = validar_datos(nuevo)
    if error:
        return jsonify({"error": error}), 400

    dispositivos = cargar_dispositivos()
    registro = {
        "id": max([d["id"] for d in dispositivos], default=0) + 1
    }
    for campo in CAMPOS_OBLIGATORIOS:
        registro[campo] = nuevo[campo]
    dispositivos.append(registro)
    guardar_dispositivos(dispositivos)
    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": registro
    }), 201


# UPDATE: actualizar la información de un dispositivo
@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True)
    error = validar_datos(datos)
    if error:
        return jsonify({"error": error}), 400

    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            for campo in CAMPOS_OBLIGATORIOS:
                dispositivo[campo] = datos[campo]
            guardar_dispositivos(dispositivos)
            return jsonify({
                "mensaje": "Dispositivo actualizado correctamente",
                "dispositivo": dispositivo
            }), 200
    return jsonify({
        "error": "Dispositivo no encontrado"
    }), 404


# DELETE: eliminar un dispositivo
@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivos.remove(dispositivo)
            guardar_dispositivos(dispositivos)
            return jsonify({
                "mensaje": "Dispositivo eliminado correctamente"
            }), 200
    return jsonify({
        "error": "Dispositivo no encontrado"
    }), 404


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
