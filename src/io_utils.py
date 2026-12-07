"""Funciones de entrada y salida para el pipeline industrial."""
import csv
from pathlib import Path


def cargar_mediciones(ruta):
    """Carga mediciones desde un archivo CSV y retorna diccionarios."""
    with Path(ruta).open(encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def guardar_resultados(ruta, registros):
    """Guarda los registros procesados en formato CSV."""
    if not registros:
        raise ValueError("No existen registros para guardar")
    campos = list(registros[0].keys())
    with Path(ruta).open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(registros)
