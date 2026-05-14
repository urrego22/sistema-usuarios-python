# Sistema Modular de Configuración y Gestión de Usuarios

**GA1-220501093-04-AA1-EV06** | Python Avanzado  
Versión: 1.0 | Autora: Sara García

---

## Descripción

Aplicación modular en Python para gestionar usuarios desde la consola.
Aplica entornos virtuales, gestión de dependencias, variables de entorno
y modularización profesional del código.

---

## Estructura del proyecto

```
sistema_usuarios/
├── app/
│   ├── __init__.py
│   ├── usuarios/
│   │   ├── __init__.py
│   │   ├── gestor.py          # Registro, listado y búsqueda
│   │   └── validaciones.py    # Validación de datos
│   └── config/
│       ├── __init__.py
│       └── settings.py        # Carga de variables de entorno
├── capturas/                  # Capturas de pantalla de la actividad
├── venv/                      # Entorno virtual (no se sube a GitHub)
├── .env                       # Variables de entorno (no se sube a GitHub)
├── .env.example               # Plantilla de variables
├── .gitignore
├── main.py                    # Punto de entrada
├── requirements.txt           # Dependencias del proyecto
└── README.md
```

---

## Cómo crear el entorno virtual

```bash
# Crear el entorno virtual
python -m venv venv

# Activar en Windows
venv\Scripts\activate

# Activar en Mac/Linux
source venv/bin/activate
```

---

## Cómo instalar las dependencias

```bash
pip install -r requirements.txt
```

---

## Cómo ejecutar el proyecto

```bash
# Con el entorno virtual activo:
python main.py
```

---

## Variables de entorno

Crea un archivo `.env` en la raíz del proyecto con las siguientes variables:

```
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
SECRET_KEY=tu_clave_secreta
```

El archivo `.env` **NO** se sube a GitHub porque contiene datos sensibles.
Usa `.env.example` como plantilla para saber qué variables configurar.

---

## Módulos y paquetes

| Módulo | Responsabilidad |
|---|---|
| `app/config/settings.py` | Carga las variables de entorno con python-dotenv |
| `app/usuarios/gestor.py` | Registro, listado y búsqueda de usuarios |
| `app/usuarios/validaciones.py` | Validación de nombre, edad y email |
| `main.py` | Menú principal e interfaz de usuario en consola |

Los archivos `__init__.py` convierten cada carpeta en un paquete de Python,
permitiendo importaciones limpias como:

```python
from app.usuarios.gestor import registrar_usuario
```

---

## Capturas de pantalla

### Creación del entorno virtual
![Entorno virtual](capturas/captura_01_entorno_virtual.png)

### Instalación de dependencias
![Dependencias](capturas/captura_02_dependencias.png)

### Estructura del proyecto
![Estructura](capturas/captura_03_estructura.png)

### Variables de entorno
![Variables](capturas/captura_04_variables.png)

### Ejecución del sistema
![Ejecución](capturas/captura_05_ejecucion.png)

### Uso del sistema
![Uso](capturas/captura_06_uso.png)

### Repositorio en GitHub
![GitHub](capturas/captura_07_github.png)

---

## Video de reflexión

🎥 [Ver video en YouTube](https://youtube.com/TU-ENLACE-AQUI)

Temas cubiertos en el video:
- Ventajas de modularizar el código
- Importancia de aislar dependencias con entornos virtuales
- Uso seguro de variables de entorno

---

## Reflexión final

La modularización permite mantener el código organizado con responsabilidades
claras por módulo, facilitando el mantenimiento y la reutilización del código.

Los entornos virtuales garantizan que las dependencias del proyecto estén
aisladas y que cualquier persona pueda reproducir el entorno exacto con
`pip install -r requirements.txt`.

Las variables de entorno protegen información sensible como contraseñas y
claves API, manteniéndolas fuera del código fuente y del repositorio.