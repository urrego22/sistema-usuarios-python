"""
main.py - Punto de entrada del Sistema de Gestión de Usuarios.
Ejecutar con: python main.py
"""

from app.config.settings import APP_NAME, APP_VERSION, ADMIN_USER
from app.usuarios.gestor import (
    registrar_usuario,
    listar_usuarios,
    buscar_usuario,
    total_usuarios,
)


def mostrar_banner():
    """Muestra el encabezado del sistema."""
    print('=' * 50)
    print(f'  {APP_NAME}  v{APP_VERSION}')
    print(f'  Administrador: {ADMIN_USER}')
    print('=' * 50)


def mostrar_menu():
    """Muestra las opciones del menú."""
    print('\n--- MENÚ PRINCIPAL ---')
    print('  1. Registrar usuario')
    print('  2. Listar usuarios')
    print('  3. Buscar usuario')
    print('  4. Total de usuarios')
    print('  5. Salir')
    print('-' * 22)


def registrar():
    """Pide datos y registra un nuevo usuario."""
    print('\n--- REGISTRAR USUARIO ---')
    nombre = input('Nombre: ')
    edad   = input('Edad: ')
    email  = input('Email: ')
    try:
        u = registrar_usuario(nombre, edad, email)
        print(f'\n✅ Usuario registrado:')
        print(f'   ID:     {u["id"]}')
        print(f'   Nombre: {u["nombre"]}')
        print(f'   Edad:   {u["edad"]} años')
        print(f'   Email:  {u["email"]}')
    except ValueError as e:
        print(f'\n❌ Error: {e}')


def listar():
    """Muestra todos los usuarios."""
    usuarios = listar_usuarios()
    print('\n--- LISTA DE USUARIOS ---')
    if not usuarios:
        print('  No hay usuarios registrados aún.')
        return
    for u in usuarios:
        print(f'  [{u["id"]}] {u["nombre"]} | {u["edad"]} años | {u["email"]}')


def buscar():
    """Busca usuarios por nombre o email."""
    termino = input('\nIngresa nombre o email a buscar: ')
    resultados = buscar_usuario(termino)
    if resultados:
        print(f'\n🔍 {len(resultados)} resultado(s):')
        for u in resultados:
            print(f'  [{u["id"]}] {u["nombre"]} | {u["email"]}')
    else:
        print('  No se encontraron coincidencias.')


def main():
    """Bucle principal."""
    mostrar_banner()
    while True:
        mostrar_menu()
        opcion = input('Elige una opción (1-5): ').strip()
        if opcion == '1':
            registrar()
        elif opcion == '2':
            listar()
        elif opcion == '3':
            buscar()
        elif opcion == '4':
            print(f'\n📊 Total de usuarios: {total_usuarios()}')
        elif opcion == '5':
            print('\n👋 ¡Hasta luego!')
            break
        else:
            print('\n⚠️  Opción no válida. Elige entre 1 y 5.')


if __name__ == '__main__':
    main()