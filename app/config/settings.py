"""
settings.py - Módulo de configuración.
Carga las variables de entorno desde el archivo .env
"""

from dotenv import load_dotenv
import os

# Cargar el archivo .env
load_dotenv()

# Leer variables de entorno
APP_NAME    = os.getenv('APP_NAME', 'Sistema Usuarios')
APP_VERSION = os.getenv('APP_VERSION', '1.0')
ADMIN_USER  = os.getenv('ADMIN_USER', 'admin')
SECRET_KEY  = os.getenv('SECRET_KEY', 'clave_por_defecto')