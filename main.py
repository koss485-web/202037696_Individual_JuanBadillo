"""Punto de entrada del pipeline ETL de monitoreo industrial."""
import argparse

from .io_utils import cargar_mediciones, guardar_resultados
from .transformations import procesar_mediciones


def ejecutar(ruta_entrada, ruta_salida):
    """Ejecuta la carga, transformación y escritura de resultados."""
    registros = cargar_mediciones(ruta_entrada)
    resultados = procesar_mediciones(registros)
    guardar_resultados(ruta_salida, resultados)
    return len(resultados)


def crear_parser():
    """Construye el analizador de argumentos del programa."""
    parser = argparse.ArgumentParser(description="Pipeline industrial")
    parser.add_argument("--input", required=True, help="CSV de entrada")
    parser.add_argument("--output", required=True, help="CSV de salida")
    return parser


if __name__ == "__main__":
    argumentos = crear_parser().parse_args()
    total = ejecutar(argumentos.input, argumentos.output)
    print(f"Registros procesados: {total}")
