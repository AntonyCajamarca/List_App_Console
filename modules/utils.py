"""
Funciones de utilidad: validación de datos y configuración de logs.
"""

import re
import os
import logging
from datetime import datetime

# ------------------------------------------------------------------
# Configuración de logging para registrar errores de forma centralizada
# (no se muestran al usuario detalles técnicos, solo mensajes claros)
# ------------------------------------------------------------------
os.makedirs("data", exist_ok=True)
logging.basicConfig(
    filename="data/app.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def es_email_valido(email: str) -> bool:
    """Valida el formato básico de un correo electrónico."""
    patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(patron, email) is not None


def es_password_segura(password: str) -> bool:
    """
    Verifica que la contraseña cumpla requisitos mínimos de seguridad:
    - Al menos 6 caracteres
    - Al menos una letra y un número
    """
    if len(password) < 6:
        return False
    if not re.search(r"[A-Za-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    return True


def solicitar_fecha_valida(mensaje: str) -> str:
    """Solicita al usuario una fecha y valida su formato hasta que sea correcta."""
    while True:
        fecha_str = input(mensaje).strip()
        try:
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
            return fecha.strftime("%Y-%m-%d")
        except ValueError:
            print("Formato de fecha inválido. Use YYYY-MM-DD (ej: 2026-07-15).")


def solicitar_hora_valida(mensaje: str) -> str:
    """Solicita al usuario una hora y valida su formato hasta que sea correcta."""
    while True:
        hora_str = input(mensaje).strip()
        try:
            hora = datetime.strptime(hora_str, "%H:%M")
            return hora.strftime("%H:%M")
        except ValueError:
            print("Formato de hora inválido. Use HH:MM (ej: 14:30).")
