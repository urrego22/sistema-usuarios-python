"""
gestor.py - Gestión de usuarios.
Registro, listado y búsqueda.
"""

from app.usuarios.validaciones import validar_nombre, validar_edad, validar_email

# Lista en memoria
_usuarios = []


def registrar_usuario(nombre: str, edad_str: str, email: str) -> dict:
    """Registra un nuevo usuario validando sus datos."""
    validar_nombre(nombre)
    edad = validar_edad(edad_str)
    validar_email(email)

    for u in _usuarios:
        if u['email'].lower() == email.lower():
            raise ValueError(f'El email {email} ya está registrado.')

    usuario = {
        'id':     len(_usuarios) + 1,
        'nombre': nombre.strip().title(),
        'edad':   edad,
        'email':  email.strip().lower(),
    }
    _usuarios.append(usuario)
    return usuario


def listar_usuarios() -> list:
    """Retorna la lista completa de usuarios."""
    return list(_usuarios)


def buscar_usuario(termino: str) -> list:
    """Busca usuarios por nombre o email."""
    termino = termino.strip().lower()
    return [
        u for u in _usuarios
        if termino in u['nombre'].lower() or termino in u['email']
    ]


def total_usuarios() -> int:
    """Retorna el número total de usuarios."""
    return len(_usuarios)