"""Reglas de validación y transformación del monitoreo industrial."""


def convertir_float(valor, campo):
    """Convierte un valor a flotante y reporta errores de calidad."""
    try:
        return float(valor)
    except (TypeError, ValueError) as error:
        raise ValueError(f"Valor inválido en {campo}: {valor}") from error


def clasificar_estado(temperatura, vibracion):
    """Clasifica el estado con umbrales operativos configurados."""
    if temperatura >= 85 or vibracion >= 7.1:
        return "critico"
    if temperatura >= 70 or vibracion >= 4.5:
        return "alerta"
    return "normal"


def transformar_registro(registro):
    """Normaliza un registro y calcula su estado operativo."""
    temperatura = convertir_float(registro.get("temperatura"),
                                  "temperatura")
    vibracion = convertir_float(registro.get("vibracion"), "vibracion")
    return {
        "timestamp": registro.get("timestamp", "").strip(),
        "equipo": registro.get("equipo", "").strip().upper(),
        "temperatura": temperatura,
        "vibracion": vibracion,
        "estado": clasificar_estado(temperatura, vibracion),
    }


def procesar_mediciones(registros):
    """Procesa una colección completa de mediciones."""
    return [transformar_registro(registro) for registro in registros]
