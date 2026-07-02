"""
Módulo de almacenamiento genérico: lectura y escritura segura de archivos JSON.
Centraliza el acceso a disco para mantener el código ordenado y evitar
duplicar manejo de errores en cada módulo.
"""

import json
import os
import logging


def leer_json(ruta: str) -> dict:
    """
    Lee un archivo JSON de forma segura.
    Si no existe o está corrupto, devuelve un diccionario vacío
    en lugar de romper la aplicación.
    """
    if not os.path.exists(ruta):
        return {}

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read().strip()
            return json.loads(contenido) if contenido else {}
    except (json.JSONDecodeError, OSError) as e:
        logging.error(f"Error al leer {ruta}: {e}")
        return {}


def escribir_json(ruta: str, datos: dict) -> bool:
    """
    Escribe datos en un archivo JSON de forma segura, creando
    directorios intermedios si no existen.
    Devuelve True si la operación fue exitosa, False en caso contrario.
    """
    try:
        directorio = os.path.dirname(ruta)
        if directorio:
            os.makedirs(directorio, exist_ok=True)

        # Se escribe primero en un archivo temporal y luego se reemplaza,
        # para evitar corromper el archivo original si algo falla a mitad
        # de la escritura.
        ruta_temporal = f"{ruta}.tmp"
        with open(ruta_temporal, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)

        os.replace(ruta_temporal, ruta)
        return True
    except OSError as e:
        logging.error(f"Error al escribir {ruta}: {e}")
        return False
