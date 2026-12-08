# src/paquete/cuento.py

def imprimir_cuento() -> None:
    """Imprime un cuento corto en la consola."""
    cuento = """
    El pequeño robot y la estrella perdida

    En un futuro no muy lejano, un robot llamado Bolt encontró una estrella
    que había caído del cielo. Aunque su programación le decía que las estrellas
    no podían estar en el suelo, Bolt decidió ayudarla a volver a casa.
    Construyó una torre de chatarra y, con un último empujón, la estrella
    brilló de nuevo en el firmamento. Bolt aprendió que, a veces, lo lógico
    no es lo más importante.
    """
    print(cuento)


def imprimir_cuento_personalizado(nombre_protagonista: str) -> None:
    """Imprime un cuento con un protagonista personalizado."""
    cuento = f"""
    El pequeño {nombre_protagonista} y la estrella perdida

    En un futuro no muy lejano, {nombre_protagonista} encontró una estrella
    que había caído del cielo...
    """
    print(cuento)