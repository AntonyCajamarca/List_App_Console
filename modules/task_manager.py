"""
Gestión de tareas: creación, listado, edición y eliminación.
Cada usuario tiene su propio archivo JSON, aislado del resto
(basado en su email), lo que evita cargar datos de otros usuarios
en memoria y mejora la eficiencia con muchos usuarios.
"""

import uuid
import logging
from modules import storage


class TaskManager:
    def __init__(self, email: str):
        self.email = email
        # Se sanitiza el email para usarlo como nombre de archivo seguro
        nombre_archivo = email.replace("@", "_at_").replace(".", "_")
        self.ruta = f"data/tasks/{nombre_archivo}.json"
        self.tareas = storage.leer_json(self.ruta)

    def _guardar(self) -> bool:
        return storage.escribir_json(self.ruta, self.tareas)

    def crear_tarea(self, titulo: str, fecha: str, hora: str, descripcion: str = ""):
        """Crea una nueva tarea con un identificador único (horario/agenda)."""
        if not titulo:
            print("El título no puede estar vacío.")
            return

        try:
            id_tarea = str(uuid.uuid4())[:8]  # ID corto y legible
            self.tareas[id_tarea] = {
                "titulo": titulo,
                "fecha": fecha,
                "hora": hora,
                "descripcion": descripcion,
                "completada": False
            }

            if self._guardar():
                print(f"Tarea creada con éxito (ID: {id_tarea}).")
            else:
                print("Error al guardar la tarea.")
        except Exception as e:
            logging.error(f"Error al crear tarea para {self.email}: {e}")
            print("Ocurrió un error inesperado al crear la tarea.")

    def listar_tareas(self):
        """Lista todas las tareas ordenadas cronológicamente (fecha y hora)."""
        if not self.tareas:
            print("No tienes tareas registradas.")
            return

        tareas_ordenadas = sorted(
            self.tareas.items(),
            key=lambda t: (t[1]["fecha"], t[1]["hora"])
        )

        print("\n--- TU HORARIO DE TAREAS ---")
        for id_tarea, datos in tareas_ordenadas:
            estado = "✔" if datos["completada"] else "✗"
            print(f"[{id_tarea}] {datos['fecha']} {datos['hora']} - "
                  f"{datos['titulo']} ({estado})")
            if datos["descripcion"]:
                print(f"      Descripción: {datos['descripcion']}")

    def editar_tarea(self, id_tarea: str):
        """Permite editar el título o el estado de una tarea existente."""
        if id_tarea not in self.tareas:
            print("No se encontró una tarea con ese ID.")
            return

        tarea = self.tareas[id_tarea]
        print("Deje el campo vacío para mantener el valor actual.")

        nuevo_titulo = input(f"Título [{tarea['titulo']}]: ").strip()
        nueva_completada = input("¿Marcar como completada? (s/n/enter=sin cambio): ").strip().lower()

        if nuevo_titulo:
            tarea["titulo"] = nuevo_titulo
        if nueva_completada == "s":
            tarea["completada"] = True
        elif nueva_completada == "n":
            tarea["completada"] = False

        if self._guardar():
            print("Tarea actualizada correctamente.")
        else:
            print("Error al actualizar la tarea.")

    def eliminar_tarea(self, id_tarea: str):
        """Elimina una tarea existente por su ID."""
        if id_tarea not in self.tareas:
            print("No se encontró una tarea con ese ID.")
            return

        del self.tareas[id_tarea]

        if self._guardar():
            print("Tarea eliminada correctamente.")
        else:
            print("Error al eliminar la tarea.")
