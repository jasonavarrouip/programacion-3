# src/paquete/operaciones_matematicas.py

def sumar(a: float, b: float) -> float:
    """Devuelve la suma de dos números."""
    return a + b

def restar(a: float, b: float) -> float:
    """Devuelve la resta de dos números."""
    return a - b

def multiplicar(a: float, b: float) -> float:
    """Devuelve el producto de dos números."""
    return a * b

def dividir(a: float, b: float) -> float:
    """Devuelve la división de dos números. Lanza ValueError si el divisor es cero."""
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b