# src/paquete/utilidades.py

def validar_numero(valor: str) -> float:
    """Convierte una cadena a float, lanzando un error si no es válido."""
    try:
        return float(valor)
    except ValueError:
        raise ValueError(f"'{valor}' no es un número válido")

def formatear_resultado(valor: float) -> str:
    """Devuelve el resultado formateado con dos decimales."""
    return f"{valor:.2f}"