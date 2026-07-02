"""
Gestión de autenticación: registro e inicio de sesión de usuarios.

Seguridad:
- Las contraseñas NUNCA se guardan en texto plano.
- Se usa bcrypt, que genera un salt aleatorio por usuario y aplica
  un hash costoso (resistente a ataques de fuerza bruta).
- Los mensajes de error de login no revelan si el correo existe o no,
  para evitar enumeración de usuarios.
"""

import bcrypt
import logging
from modules import storage, utils

RUTA_USUARIOS = "data/users.json"


class AuthManager:
    def __init__(self):
        self.usuarios = storage.leer_json(RUTA_USUARIOS)

    def registrar_usuario(self, email: str, password: str) -> bool:
        """Registra un nuevo usuario validando datos y hasheando la contraseña."""
        if not utils.es_email_valido(email):
            print("Correo electrónico no válido.")
            return False

        if email in self.usuarios:
            print("Este correo ya está registrado.")
            return False

        if not utils.es_password_segura(password):
            print("La contraseña debe tener al menos 6 caracteres, "
                  "incluyendo letras y números.")
            return False

        try:
            # bcrypt.gensalt() genera un salt único por usuario automáticamente
            hash_password = bcrypt.hashpw(
                password.encode("utf-8"), bcrypt.gensalt()
            ).decode("utf-8")

            self.usuarios[email] = {"password_hash": hash_password}

            if storage.escribir_json(RUTA_USUARIOS, self.usuarios):
                print("Usuario registrado exitosamente.")
                return True

            print("Error al guardar el usuario. Intente nuevamente.")
            return False

        except Exception as e:
            logging.error(f"Error al registrar usuario {email}: {e}")
            print("Ocurrió un error inesperado durante el registro.")
            return False

    def iniciar_sesion(self, email: str, password: str) -> bool:
        """Valida las credenciales del usuario comparando el hash de la contraseña."""
        usuario = self.usuarios.get(email)

        if not usuario:
            print("Credenciales inválidas.")
            return False

        try:
            password_valida = bcrypt.checkpw(
                password.encode("utf-8"),
                usuario["password_hash"].encode("utf-8")
            )

            if password_valida:
                print(f"Bienvenido/a, {email}.")
                return True

            print("Credenciales inválidas.")
            return False

        except Exception as e:
            logging.error(f"Error al iniciar sesión para {email}: {e}")
            print("Ocurrió un error inesperado al iniciar sesión.")
            return False
