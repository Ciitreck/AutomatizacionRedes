# Automatización de Redes

Proyecto de práctica para documentar, paso a paso, la configuración de un entorno de desarrollo en Python orientado a la automatización de redes: desde revisar el sistema operativo hasta dejar el primer "Hola Mundo" publicado en GitHub.

## 📋 Requisitos

- Windows 10/11
- [Python 3.x](https://www.python.org/downloads/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Git](https://git-scm.com/)
- [VMware Workstation Pro](https://www.vmware.com/) y GNS3 GUI / GNS3 VM
- Cuenta de [GitHub](https://github.com/)

Las bibliotecas de Python del proyecto (Flask y sus dependencias) están en [`requirements.txt`](requirements.txt). Con el entorno virtual activo se instalan con:

```bash
python -m pip install -r requirements.txt
```

## 🚀 Hola Mundo

El punto de partida del proyecto es [`main.py`](src/main.py), un script mínimo que imprime un saludo por consola:

```python
#   My first Hello World
def helloWorld():
    print("Hello World!")

if __name__ == "__main__":
    helloWorld()
```

Para ejecutarlo desde la raíz del repositorio:

```bash
python src/main.py
```

Este pequeño script sirve como prueba de humo: si se ejecuta sin errores, confirma que Python está bien instalado, que el entorno virtual quedó activo y que el editor está correctamente configurado para correr código.

## 🖼️ Evidencias del proceso (`docs/`)

La carpeta [`docs/`](docs) contiene las capturas de pantalla que documentan cada etapa de la configuración del entorno:

| # | Imagen | Descripción |
|---|--------|-------------|
| 1 | [`01-sistema-operativo.png`](docs/01-sistema-operativo.png) | Salida del comando `systeminfo`, verificando la versión de Windows, hardware y configuración de red del equipo de trabajo. |
| 2 | [`02-python-vscode.png`](docs/02-python-vscode.png) | Visual Studio Code recién configurado, con las extensiones de Python, Pylance y Python Debugger instaladas. |
| 3 | [`03-python-vscode.png`](docs/03-python-vscode.png) | Verificación de la instalación de Python desde la terminal con `python --version`. |
| 4 | [`04-entorno-virtual.png`](docs/04-entorno-virtual.png) | Creación y activación del entorno virtual (`venv`), incluyendo el ajuste de la política de ejecución de PowerShell para poder activarlo. |
| 5 | [`05-hola-mundo.png`](docs/05-hola-mundo.png) | Editor mostrando el script `hola_mundo.py` con el clásico `print("Hello, World!")` listo para ejecutarse. |
| 6 | [`06-git.png`](docs/06-git.png) | Verificación de la instalación de Git con `git --version`. |
| 7 | [`07-git-identidad.png`](docs/07-git-identidad.png) | Configuración de la identidad de Git (`user.name` y `user.email`) usada para firmar los commits. |
| 8 | [`08-github.png`](docs/08-github.png) | Conexión del repositorio local con GitHub (`git remote add origin`) y primer `git push` hacia la rama `main`. |
| 9 | [`09-postman.png`](docs/09-postman.png) | Configuración y pruebas de API utilizando Postman para la automatización de servicios de red. |
| 10 | [`10-openconnect.png`](docs/10-openconnect.png) | Establecimiento y verificación de la conexión VPN segura mediante OpenConnect. |
| 11 | [`11-docker.png`](docs/11-docker.png) | Comprobación del funcionamiento de contenedores y entornos aislados con Docker Desktop. |
| 12 | [`12-gns3.png`](docs/12-gns3.png) | Interfaz gráfica de GNS3 GUI ejecutándose de manera local para el diseño de topologías. |
| 14 | [`14-vmware.png`](docs/14-vmware.png) | VMware Workstation Pro abierto con la máquina virtual GNS3 VM listada en el entorno de virtualización. |
| 15 | [`15-importacion-gns3-vm.png`](docs/15-importacion-gns3-vm.png) | Proceso de importación de la máquina virtual de GNS3 en formato `.ova` hacia VMware Workstation. |
| 16 | [`16-integracion-gns3.png`](docs/16-integracion-gns3.png) | Enlace exitoso entre GNS3 GUI y la GNS3 VM, confirmando los servidores activos con indicadores verdes. |

En conjunto, estas capturas trazan la ruta completa: **revisar el sistema → instalar y validar herramientas → crear el entorno virtual → escribir y correr el primer script → versionar el proyecto con Git → publicarlo en GitHub**.

## 🐳 Ejecutar con Docker

El proyecto incluye un [`Dockerfile`](Dockerfile) basado en `python:3.14-slim` para correr el script sin instalar Python localmente. Primero se construye la imagen (`build`) y después se levanta el contenedor (`run`).

### Linux / macOS (con `make`)

```bash
make build
make run
```

### Windows (manual, sin `make`)

En Windows no viene `make` instalado por defecto, así que los comandos de Docker se ejecutan directamente:

```bash
docker build -t automatizacion-redes .
docker run --rm automatizacion-redes
```

## 📈 Avance del proyecto integrador

### Práctica 1
Preparación de la estación de automatización de redes.
Estado: Completada.

### Práctica 2
Construcción de la red simulada en GNS3.
Estado: Completada.
Documentación: [docs/practica-02](docs/practica-02/README.md)

### Práctica 3
Primer programa de Python para representar información de dispositivos.
Estado: Completada.
Descripción: Se desarrolló un programa en Python capaz de representar y mostrar información básica de los dispositivos de la infraestructura simulada.
Código: [src/dispositivos.py](src/dispositivos.py)
Documentación: [docs/practica-03](docs/practica-03/README.md)

Próximo paso: Desarrollar programas que permitan procesar y automatizar información relacionada con la infraestructura de red.

### Práctica 4
Recursos de colaboración y comunidades de apoyo.
Estado: Completada.
Descripción: Identificamos y analizamos las páginas oficiales y los foros de ayuda de Python, GNS3 y Netmiko. También armamos una guía en equipo para saber cómo buscar errores de código y dejar todo guardado en nuestro repositorio.
Documentación: [docs/practica-04](docs/practica-04/README.md)

Próximo paso: Seguir programando los scripts en Python y usar estas páginas de ayuda cuando algo no funcione en la red.

### Actividad 4.2
Exploración de Cisco DevNet y las certificaciones de automatización de Cisco.
Estado: Completada.
Descripción: Se revisaron los recursos de Cisco DevNet (documentación, Learning Labs, Sandbox y Code Exchange) y las certificaciones vigentes de la ruta Cisco Automation (CCNA, CCNP y CCIE Automation), que sustituyó a la ruta DevNet el 3 de febrero de 2026.
Documentación: [docs/actividad-devnet](docs/actividad-devnet/README.md) · Reporte: [reporte.pdf](docs/actividad-devnet/reporte.pdf)

Próximo paso: Practicar SSH, RESTCONF y NETCONF en el Sandbox de DevNet antes de conectar Python a los routers de GNS3.

### Práctica 5
Mi primer script en Python para la automatización de redes.
Estado: Completada.
Descripción: En la topología `MiPrimerScript` de GNS3, el Network Automation Container (NAC) se conecta por Telnet al router R1 y un script de Python le asigna Loopback 0 (1.1.1.1) y Loopback 1 (2.2.2.2) y activa OSPF en el área 0. Es el primer paso del proyecto integrador en el que el programa ya no solo representa a los dispositivos (Práctica 3), sino que les envía configuración. Como no se contó con la imagen Cisco IOSv, R1 se implementó con FRRouting; el script también trae los comandos de Cisco IOS.
Código: [src/automatizacion_telnet.py](src/automatizacion_telnet.py)
Documentación: [docs/practica-05](docs/practica-05/README.md)

Próximo paso: Cambiar Telnet por SSH con Netmiko y configurar varios routers desde una lista.

### Actividad: Sistema de control de versiones
Uso de Git para registrar los cambios de un archivo.
Estado: Completada.
Descripción: Se creó un archivo de texto y se modificó en tres versiones, cada una en su propio commit, sobre qué es el control de versiones, para qué sirve Git y para qué sirven las ramas.
Documentación: [actividad-control-versiones/registro.txt](actividad-control-versiones/registro.txt)

### Práctica 6
Más scripts en Python para la automatización de redes.
Estado: Completada.
Descripción: Se construyeron tres topologías en GNS3 (dos routers, una LAN y dos redes interconectadas) y un script de Python para cada una, que se conecta por Telnet, configura los routers FRRouting y consulta el resultado. Como `telnetlib` ya no existe desde Python 3.13, se usa un cliente Telnet propio hecho con `socket`.
Código: [src/practica_06](src/practica_06)
Documentación: [docs/practica-06](docs/practica-06/README.md)

Próximo paso: Cambiar Telnet por SSH con Netmiko.

### Práctica 7-8
Gestión de datos, diseño de una API REST y pruebas unitarias.
Estado: Completada.
Descripción: La información de los dispositivos de la topología de GNS3 se guardó en `data/dispositivos.json` y se comparó con YAML y XML. Se escribieron funciones para leer, buscar y validar dispositivos, con 8 pruebas unitarias en `unittest`, y se diseñaron los endpoints de la API REST.
Código: [src/gestion_datos.py](src/gestion_datos.py) · Pruebas: [tests/test_gestion_datos.py](tests/test_gestion_datos.py)
Documentación: [docs/practica-07](docs/practica-07/README.md)

Próximo paso: Programar la API REST con Flask.

### Práctica 9-10
Desarrollo de una API REST con Flask para la gestión de dispositivos de red.
Estado: Completada.
Descripción: Se programó la API diseñada en la Práctica 7-8. Permite consultar, registrar, actualizar y eliminar dispositivos (CRUD) con los métodos GET, POST, PUT y DELETE, valida los datos recibidos y guarda cada cambio en `data/dispositivos.json`. Se ejecuta con `python src/api/app.py` en `http://127.0.0.1:5000`.
Código: [src/api/app.py](src/api/app.py)
Documentación: [docs/practica-09](docs/practica-09/README.md)

Próximo paso: Probar la API con Postman (Práctica 11-12).

## 📄 Licencia

Este proyecto está bajo la licencia [MIT](LICENSE).
