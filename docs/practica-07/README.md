# Práctica 7-8: Gestión de datos, API REST y pruebas unitarias

## 1. Objetivo de la actividad
Organizar y representar la información de los dispositivos de red mediante estructuras de datos y formatos estandarizados, comprender los fundamentos de las API REST, diseñar los recursos y endpoints del proyecto e implementar pruebas unitarias en Python para validar el correcto funcionamiento de las funciones de gestión de datos.

## 2. Descripción de los datos utilizados
Se registró la información de los dispositivos de red de la topología simulada en GNS3 en el archivo `data/dispositivos.json`:

| ID | Nombre | Tipo | Dirección IP | Estado |
| :--- | :--- | :--- | :--- | :--- |
| 1 | CiscoIOSv15.9(3)M6-1 | Router | 10.1.1.1 | Activo |
| 2 | CiscoIOSv15.9(3)M6-2 | Router | 10.1.1.2 | Activo |
| 3 | CiscoIOSvL215.2(20200924:215240)-1 | Switch | 10.1.1.3 | Activo |

## 3. Formatos de intercambio de datos (JSON, YAML y XML)
* **JSON:** Usa llaves `{}` y pares clave-valor. Es ligero, estándar en servicios web y soportado de forma nativa por Python.
* **YAML:** Usa sangría con espacios y dos puntos `:`, eliminando llaves y comillas. Es el formato más legible para humanos.
* **XML:** Estructura los datos mediante etiquetas de apertura y cierre (`<etiqueta>`). Es muy estricto pero genera más volumen de texto.

**Elección para el proyecto:** Se seleccionó **JSON** porque Python lo procesa de forma nativa con el módulo `json`, ocupa poco espacio en red y es el estándar para APIs REST. *(Los ejemplos de cada formato se encuentran en `docs/practica-07/formatos-datos/`)*.

## 4. Funciones desarrolladas (`src/gestion_datos.py`)
* **`cargar_dispositivos(ruta)`:** Recibe la ruta del archivo JSON, lo abre en modo lectura UTF-8 y devuelve la lista de diccionarios con los dispositivos.
* **`buscar_dispositivo(dispositivos, identificador)`:** Recibe la lista de dispositivos y un ID; recorre la lista y devuelve el diccionario coincidente o `None` si no existe.
* **`validar_dispositivo(dispositivo)`:** Recibe un diccionario de dispositivo y verifica que contenga los campos obligatorios (`nombre`, `tipo`, `ip`, `estado`), que sean cadenas de texto (`str`) y que no estén vacíos. Devuelve `True` o `False`.

## 5. Pruebas unitarias (`tests/test_gestion_datos.py`)
Se implementaron **8 pruebas unitarias** usando la librería `unittest`:
1. `test_buscar_dispositivo_existente`: Comprueba que encuentra un equipo por su ID.
2. `test_buscar_dispositivo_inexistente`: Verifica que devuelva `None` si el ID no existe.
3. `test_validar_dispositivo_correcto`: Valida que acepte un dispositivo con todos sus datos correctos.
4. `test_validar_dispositivo_incompleto`: Verifica que rechace un dispositivo al que le falta un campo obligatorio.
5. `test_cargar_dispositivos`: Comprueba la lectura correcta desde un archivo JSON temporal.
6. `test_validar_nombre_vacio`: Rechaza dispositivos con nombre en blanco o solo espacios.
7. `test_validar_ip_vacia`: Rechaza dispositivos sin dirección IP.
8. `test_validar_tipo_dato_incorrecto`: Rechaza dispositivos donde un campo obligatorio no sea cadena de texto.

## 6. Comandos utilizados y resultados obtenidos
Comando ejecutado desde la raíz del repositorio:
```bash
python -m unittest discover -s tests -v
```
**Resultado:** Se ejecutaron las 8 pruebas (`Ran 8 tests`) y todas finalizaron con estado `OK` sin errores. *(Evidencia guardada en `docs/practica-07/evidencias/`)*.

## 7. Conceptos fundamentales de API REST
* **API:** Interfaz que permite la comunicación e intercambio de datos entre dos sistemas de software.
* **REST:** Estilo de arquitectura basado en estándares web para diseñar servicios ligeros y escalables.
* **Recurso:** Entidad o conjunto de datos que administra la API (en este proyecto, los dispositivos de red).
* **Endpoint:** URL específica donde se accede a un recurso (`/api/dispositivos`).
* **Protocolo HTTP:** Conjunto de reglas de comunicación mediante solicitudes (peticiones del cliente) y respuestas (resultados del servidor).
* **Métodos HTTP:** `GET` (consultar), `POST` (crear), `PUT` (actualizar) y `DELETE` (eliminar).
* **Códigos de estado HTTP:** Indicadores numéricos del resultado de la petición (`200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`).

## 8. Diseño de endpoints propuestos
Recurso principal: `/api/dispositivos`

| Método | Endpoint | Información que recibe | Operación que realiza | Respuesta esperada | Código HTTP |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GET** | `/api/dispositivos` | Ninguna | Lee y obtiene todos los dispositivos. | Lista completa en formato JSON. | `200 OK` |
| **GET** | `/api/dispositivos/1` | ID del equipo en la URL | Busca el dispositivo con ese ID. | Datos del dispositivo o error. | `200 OK` / `404 Not Found` |
| **POST** | `/api/dispositivos` | JSON con datos del equipo | Valida y registra el nuevo dispositivo. | Confirmación y equipo creado. | `201 Created` / `400 Bad Request` |
| **PUT** | `/api/dispositivos/1` | ID en URL y JSON actualizado | Busca el equipo y actualiza sus datos. | Equipo con datos modificados. | `200 OK` / `400 Bad Request` / `404 Not Found` |
| **DELETE** | `/api/dispositivos/1` | ID del equipo en la URL | Busca y elimina el dispositivo. | Mensaje de eliminación exitosa. | `200 OK` / `404 Not Found` |

## 9. Conclusiones
Estructurar los datos de red en formato JSON facilita su lectura, validación y automatización sin errores. Implementar pruebas unitarias aisladas garantiza que cada función opere correctamente antes de integrarla en la API REST con Flask en las siguientes etapas del proyecto.
