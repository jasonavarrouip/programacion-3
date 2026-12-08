import random

class JuegoAdivinanza:
    """
    Clase que representa el juego de adivinar un número.
    Aplica conceptos de POO, encapsulamiento y manejo de errores
    """
    
    # Atributo de clase (Módulo 4 y 6): Diccionario con los niveles (Módulo 2)
    NIVELES = {
        "facil": 10,
        "medio": 20,
        "dificil": 50
    }

    def __init__(self, dificultad: str = "medio", max_intentos: int = 5) -> None:
        """
        Inicializa una nueva partida del juego.
        
        Args:
            dificultad (str): Nivel de dificultad ('facil', 'medio', 'dificil').
            max_intentos (int): Cantidad máxima de intentos permitidos.
        """
        self.__dificultad = dificultad.lower()
        # Obtenemos el límite del diccionario, por defecto 20 si no coincide
        self.__rango_maximo = self.NIVELES.get(self.__dificultad, 20)
        
        # Atributos privados (Encapsulamiento - Módulo 6)
        self.__numero_secreto = random.randint(1, self.__rango_maximo)
        self.__max_intentos = max_intentos
        self.__intentos_realizados = 0
        self.__adivinado = False

    # Propiedades (@property) para leer atributos privados de forma segura (Módulo 6)
    @property
    def rango_maximo(self) -> int:
        return self.__rango_maximo

    @property
    def intentos_realizados(self) -> int:
        return self.__intentos_realizados

    def jugar(self) -> None:
        """Ejecuta el bucle principal del juego."""
        print("\n" + "="*50)
        print(f"¡Bienvenido! He pensado un número entre 1 y {self.__rango_maximo}.")
        print(f"Tienes {self.__max_intentos} intentos para adivinarlo.")
        print("="*50)

        while self.__intentos_realizados < self.__max_intentos and not self.__adivinado:
            try:
                # Entrada del usuario
                entrada = input(f"\nIntento {self.__intentos_realizados + 1}/{self.__max_intentos}. Ingresa tu número: ")
                intento = int(entrada)

                # Validación de rango
                if intento < 1 or intento > self.__rango_maximo:
                    print(f"⚠️ Por favor, ingresa un número dentro del rango (1-{self.__rango_maximo}).")
                    continue # No cuenta como intento si el número está fuera de rango

                # Contabilizar el intento válido
                self.__intentos_realizados += 1

                # Lógica de comparación
                if intento == self.__numero_secreto:
                    print(f"\n🎉 ¡Felicidades! Has adivinado el número {self.__numero_secreto} en {self.__intentos_realizados} intentos.")
                    self.__adivinado = True
                elif intento < self.__numero_secreto:
                    print("📈 El número secreto es MAYOR.")
                else:
                    print("📉 El número secreto es MENOR.")

            except ValueError:
                # Manejo de errores si el usuario ingresa letras o símbolos (Módulo 3)
                print("❌ Entrada inválida. Por favor, ingresa un número entero.")

        # Condición de derrota
        if not self.__adivinado:
            print(f"\n💀 ¡Se acabaron los intentos! El número secreto era {self.__numero_secreto}.")


def main() -> None:
    """Función principal que maneja la ejecución y repetición del juego."""
    while True:
        print("\n--- SELECCIONA LA DIFICULTAD ---")
        print("1. Fácil (1 al 10)")
        print("2. Medio (1 al 20)")
        print("3. Difícil (1 al 50)")
        
        opcion = input("Ingresa el número de tu opción (1/2/3): ")
        
        # Asignación de dificultad según la elección
        if opcion == "1":
            dificultad_elegida = "facil"
        elif opcion == "3":
            dificultad_elegida = "dificil"
        else:
            if opcion != "2":
                print("Opción no válida. Seleccionando dificultad MEDIA por defecto.")
            dificultad_elegida = "medio"
            
        # Instanciamos el objeto (Creación de objetos - Módulo 4)
        partida = JuegoAdivinanza(dificultad=dificultad_elegida)
        partida.jugar()
        
        # Extensión: Repetir juego
        jugar_de_nuevo = input("\n¿Quieres jugar otra vez? (s/n): ").strip().lower()
        if jugar_de_nuevo != 's':
            print("\n¡Gracias por jugar! Hasta luego.")
            break


if __name__ == "__main__":
    # Punto de entrada del programa
    main()