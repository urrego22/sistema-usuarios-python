"""
validaciones.py - Validaciones de datos de usuario.
"""


def validar_nombre(nombre: str) -> bool:
    """Valida que el nombre no esté vacío y tenga al menos 2 caracteres."""
    if not nombre or not nombre.strip():
        raise ValueError('El nombre no puede estar vacío.')
    if len(nombre.strip()) < 2:
        raise ValueError('El nombre debe tener al menos 2 caracteres.')
    if not nombre.replace(' ', '').isalpha():
        raise ValueError('El nombre solo puede contener letras y espacios.')
    return True


def validar_edad(edad_str: str) -> int:
    """Valida que la edad sea un número entero entre 0 y 120."""
    try:
        edad = int(edad_str)
    except ValueError:
        raise ValueError('La edad debe ser un número entero.')
    if edad < 0 or edad > 120:
        raise ValueError('La edad debe estar entre 0 y 120.')
    return edad


def validar_email(email: str) -> bool:
    """Valida formato básico de email."""
    if '@' not in email or '.' not in email.split('@')[-1]:
        raise ValueError('El email no tiene un formato válido.')
    return True