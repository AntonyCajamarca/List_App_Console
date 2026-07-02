"""
==========================================================
 Aplicación de Lista de Tareas Personal - Consola
==========================================================
Punto de entrada principal. Permite registro/login de
usuarios (contraseñas hasheadas con bcrypt) y la gestión
de un horario de tareas por fecha y hora, almacenado en
archivos JSON de forma organizada dentro de /data.
==========================================================
"""

from modules.auth_manager import AuthManager
from modules.task_manager import TaskManager
from modules import utils


def menu_tareas(email: str):
    """Muestra el menú de gestión de tareas para el usuario autenticado."""
    task_manager = TaskManager(email)

    while True:
        print("\n===== MENÚ DE TAREAS =====")
        print("1. Crear tarea")
        print("2. Ver horario de tareas")
        print("3. Editar tarea")
        print("4. Eliminar tarea")
        print("5. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            titulo = input("Título de la tarea: ").strip()
            fecha = utils.solicitar_fecha_valida("Fecha (YYYY-MM-DD): ")
            hora = utils.solicitar_hora_valida("Hora (HH:MM): ")
            descripcion = input("Descripción (opcional): ").strip()
            task_manager.crear_tarea(titulo, fecha, hora, descripcion)

        elif opcion == "2":
            task_manager.listar_tareas()

        elif opcion == "3":
            task_manager.listar_tareas()
            id_tarea = input("ID de la tarea a editar: ").strip()
            task_manager.editar_tarea(id_tarea)

        elif opcion == "4":
            task_manager.listar_tareas()
            id_tarea = input("ID de la tarea a eliminar: ").strip()
            task_manager.eliminar_tarea(id_tarea)

        elif opcion == "5":
            print(f"Sesión cerrada. ¡Hasta pronto, {email}!")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


def menu_principal():
    """Muestra el menú principal de autenticación."""
    auth = AuthManager()

    while True:
        print("\n===== LISTA DE TAREAS PERSONAL =====")
        print("1. Registrarse")
        print("2. Iniciar sesión")
        print("3. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            email = input("Correo electrónico: ").strip()
            password = input("Contraseña: ").strip()
            auth.registrar_usuario(email, password)

        elif opcion == "2":
            email = input("Correo electrónico: ").strip()
            password = input("Contraseña: ").strip()

            if auth.iniciar_sesion(email, password):
                menu_tareas(email)

        elif opcion == "3":
            print("¡Hasta luego!")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
