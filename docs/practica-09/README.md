# Práctica 9-10: API REST con Flask para la gestión de dispositivos de red

## 1. Objetivo de la API
Administrar la información de los dispositivos de red del proyecto integrador mediante una API REST hecha con Flask. La API permite consultar, registrar, actualizar y eliminar dispositivos (CRUD) y guarda cada cambio en `data/dispositivos.json`, que es el mismo archivo que se diseñó en la Práctica 7-8.

## 2. Tecnologías utilizadas
| Tecnología | Versión | Uso |
| :--- | :--- | :--- |
| Python | 3.14.3 | Lenguaje del proyecto. |
| Flask | 3.1.3 | Framework para crear la API y sus rutas. |
| JSON | — | Formato de los datos que se guardan y se intercambian. |
| unittest | Biblioteca estándar | Pruebas unitarias de la Práctica 7-8. |
| urllib | Biblioteca estándar | Script de prueba que envía las solicitudes POST, PUT y DELETE. |
| Visual Studio Code y Git | — | Edición del código y control de versiones. |

## 3. Estructura de archivos
```
automatizacion-redes/
├── src/
│   ├── api/
│   │   ├── app.py            # Aplicación Flask: endpoints y operaciones CRUD
│   │   └── prueba_api.py     # Prueba temporal que envía solicitudes HTTP a la API
│   └── gestion_datos.py      # Funciones de lectura, búsqueda y validación (Práctica 7-8)
├── data/
│   └── dispositivos.json     # Información que administra la API
├── tests/
│   └── test_gestion_datos.py # Pruebas unitarias (Práctica 7-8)
├── docs/
│   ├── practica-07/          # Documentación de la Práctica 7-8
│   └── practica-09/          # Esta documentación y sus evidencias
└── requirements.txt          # Dependencias del proyecto
```

> La práctica pide la documentación en `docs/practica-08/`. En este repositorio cada práctica doble se guarda con el número con el que empieza (la 7-8 está en `docs/practica-07/`), así que la 9-10 quedó en `docs/practica-09/`.

## 4. Instalación de dependencias
Desde la raíz del repositorio, con el entorno virtual activo:
```powershell
venv\Scripts\activate
python -m pip install Flask
python -m pip freeze > requirements.txt
python -c "import flask; print('Flask instalado correctamente')"
```
Para instalar todo en otra computadora basta con `python -m pip install -r requirements.txt`.

## 5. Ejecución de Flask
```powershell
python src/api/app.py
```
El servidor queda en `http://127.0.0.1:5000/`. Para detenerlo se usa `Ctrl+C`.

## 6. Endpoints
| Método | Endpoint | Recibe | Operación | Respuesta | Código HTTP |
| :--- | :--- | :--- | :--- | :--- | :--- |
| GET | `/` | Nada | Comprueba que la API funciona. | Mensaje y estado. | 200 |
| GET | `/api/dispositivos` | Nada | Consulta todos los dispositivos. | Lista en JSON. | 200 |
| GET | `/api/dispositivos/<id>` | ID en la URL | Consulta un dispositivo. | El dispositivo o un error. | 200 / 404 |
| POST | `/api/dispositivos` | JSON con `nombre`, `tipo`, `ip`, `estado` | Registra un dispositivo con un ID nuevo. | Mensaje y dispositivo creado. | 201 / 400 |
| PUT | `/api/dispositivos/<id>` | ID en la URL y JSON con los cuatro campos | Reemplaza los datos editables. | Mensaje y dispositivo actualizado. | 200 / 400 / 404 |
| DELETE | `/api/dispositivos/<id>` | ID en la URL | Elimina el dispositivo. | Mensaje de confirmación. | 200 / 404 |

## 7. Operaciones CRUD
* **Funciones base:** `cargar_dispositivos()` lee `dispositivos.json` y `guardar_dispositivos()` lo vuelve a escribir con sangría de 4 espacios y acentos sin escapar (`ensure_ascii=False`). La ruta del archivo se calcula desde `app.py` con `Path(__file__).resolve().parents[2]`, por eso funciona sin importar desde qué carpeta se ejecute.
* **Validación:** `validar_datos()` revisa que la solicitud traiga un objeto JSON y que `nombre`, `tipo`, `ip` y `estado` existan, sean texto y no estén vacíos. POST y PUT la usan; si falla, la API responde `400` con el motivo.
* **Create (POST):** calcula el ID como el mayor ID existente + 1, agrega el registro y guarda el archivo. Solo se guardan los cuatro campos del dispositivo: si el cliente manda campos extra o su propio `id`, se ignoran.
* **Read (GET):** devuelve la lista completa o busca el dispositivo por ID; si no existe responde `404`.
* **Update (PUT):** busca el ID y reemplaza los cuatro campos editables; el ID no cambia.
* **Delete (DELETE):** quita el registro de la lista y guarda el archivo.

## 8. Ejemplos de solicitudes y respuestas
**POST `/api/dispositivos`**
```json
{ "nombre": "Router-R3", "tipo": "Router", "ip": "192.168.1.5", "estado": "Activo" }
```
Respuesta `201`:
```json
{
  "mensaje": "Dispositivo registrado correctamente",
  "dispositivo": { "id": 4, "nombre": "Router-R3", "tipo": "Router", "ip": "192.168.1.5", "estado": "Activo" }
}
```
**PUT `/api/dispositivos/4`** con `"estado": "Inactivo"` → `200` y `"Dispositivo actualizado correctamente"`.

**DELETE `/api/dispositivos/5`** → `200` y `"Dispositivo eliminado correctamente"`; repetirlo devuelve `404`.

**Errores:**
| Caso | Código | Respuesta |
| :--- | :--- | :--- |
| ID que no existe | 404 | `{"error": "Dispositivo no encontrado"}` |
| Falta un campo | 400 | `{"error": "Falta el campo obligatorio: tipo"}` |
| Campo vacío | 400 | `{"error": "El campo ip no puede estar vacío"}` |
| El cuerpo no es JSON | 400 | `{"error": "Se requiere un objeto JSON válido"}` |

Postman se usará en la Práctica 11-12. Mientras tanto, las solicitudes POST, PUT y DELETE se enviaron con `src/api/prueba_api.py`:
```powershell
python src/api/prueba_api.py consultar
python src/api/prueba_api.py crear
python src/api/prueba_api.py actualizar
python src/api/prueba_api.py eliminar
```

## 9. Evidencias de ejecución
Todas las capturas están en [`evidencias/`](evidencias/).

| Archivo | Qué muestra |
| :--- | :--- |
| `01-flask.png` | Instalación de Flask, `requirements.txt` actualizado y comprobación de la importación. |
| `02-datos.png` | `dispositivos.json` con los 3 dispositivos de la Práctica 7-8 antes de usar la API. |
| `03-servidor.png` | Flask iniciado en `http://127.0.0.1:5000`. |
| `04-navegador-inicio.png` | Ruta `/` en el navegador: la API está funcionando. |
| `05-navegador-lista.png` | `GET /api/dispositivos` con la lista completa. |
| `06-navegador-id1.png` / `07-navegador-id99.png` | Consulta por ID: existente (200) e inexistente (404). |
| `08-prueba-consultar.png` | Las mismas consultas desde el script, con su código HTTP. |
| `09-prueba-crear.png` | POST de Router-R3 (201) y dos registros rechazados (400). |
| `10-prueba-actualizar.png` | PUT a Inactivo (200), consulta del cambio, ID inexistente (404) y datos incompletos (400). |
| `11-prueba-eliminar.png` | Registro temporal, DELETE (200), lista sin él y segundo DELETE (404). |
| `12-servidor-registro.png` | Registro de Flask con cada solicitud y su código. |
| `13-json-final.png` | `dispositivos.json` después de las pruebas: Router-R3 guardado como Inactivo. |
| `14-servidor-reinicio.png` / `15-navegador-reinicio.png` | Servidor reiniciado: la información sigue disponible. |
| `16-unittest.png` | Las 8 pruebas unitarias de la Práctica 7-8 pasan (`OK`). |
| `17-vscode.png` | `app.py` y la estructura del proyecto en VS Code. |

Las líneas `GET /favicon.ico ... 404` del registro las genera el navegador al buscar el ícono de la pestaña; la API no tiene esa ruta y no afecta a las pruebas.

## 10. Pruebas unitarias (Práctica 7-8)
```powershell
python -m unittest discover -s tests -v
```
Se ejecutaron las 8 pruebas y todas terminaron en `OK`. No se modificó `gestion_datos.py`, así que las pruebas no cambiaron.

## 11. Problemas y soluciones
* **`pip install` fallaba con "Fatal error in launcher".** Causa: el entorno virtual se creó en otra carpeta (OneDrive) y después se movió; `pip.exe` sigue apuntando a la ruta vieja. Solución: usar `python -m pip`, que ejecuta pip con el Python del entorno actual.
* **`requirements.txt` quedó en UTF-16.** Causa: en Windows PowerShell 5.1, `>` guarda los archivos en UTF-16 y Git los trata como binarios. Solución: generar el archivo de nuevo en UTF-8.
* **VS Code subraya `flask` como no encontrado.** Causa: el editor usa el Python global, no el del entorno virtual. Solución: seleccionar el intérprete `venv` en VS Code; la API funciona igual porque se ejecuta con el Python del entorno.

## 12. Conclusiones del equipo
* **Función de Flask:** convierte nuestras funciones de Python en un servidor web. Cada ruta (`@app.route`) se asocia a una URL y a un método HTTP, y Flask se encarga de recibir la solicitud y devolver la respuesta.
* **GET, POST, PUT y DELETE:** GET solo consulta y no cambia nada; POST crea un registro nuevo; PUT reemplaza los datos de uno que ya existe; DELETE lo elimina. La URL puede ser la misma (`/api/dispositivos/4`) y lo que cambia la operación es el método.
* **Comunicación cliente-API:** el cliente (navegador o script) envía una solicitud HTTP con un método, una URL y, si hace falta, un cuerpo JSON. La API la procesa y contesta con JSON y un código de estado (200, 201, 400 o 404) que indica si funcionó.
* **Importancia de JSON:** Python lo convierte directamente en listas y diccionarios, es el formato estándar de las APIs REST y tanto personas como programas pueden leerlo.
* **Conservación de la información:** cada operación que modifica datos vuelve a escribir `dispositivos.json`. Lo comprobamos reiniciando el servidor: Router-R3 siguió apareciendo como Inactivo.
* **Dificultades:** el entorno virtual movido de carpeta, que rompió `pip.exe`, y la codificación de `requirements.txt` en PowerShell. También hubo que probar los casos de error (campos faltantes, vacíos, IDs inexistentes) y no solo los casos correctos.
* **Ventajas:** cualquier programa puede consultar o modificar el inventario de dispositivos con solicitudes HTTP, sin abrir el archivo a mano, y los datos se validan siempre de la misma forma. Es la base para conectar después la automatización de los equipos con este inventario.
