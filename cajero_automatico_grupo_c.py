class Usuario:
    """
    Clase que representa a un usuario del cajero.
    Aplica encapsulamiento (Módulo 6) para proteger el saldo y el PIN
    """
    def __init__(self, nombre: str, pin: str, saldo_inicial: float = 1000.0):
        self.nombre = nombre
        self.__pin = pin  # Atributo privado
        self.__saldo = saldo_inicial  # Atributo privado
        self.__historial = []  # Lista para registrar movimientos (Módulo 2)

    # Propiedad de solo lectura para el saldo (Módulo 6)
    @property
    def saldo(self) -> float:
        return self.__saldo

    # Propiedad de solo lectura para el historial (Módulo 6)
    @property
    def historial(self) -> list:
        return self.__historial

    def validar_pin(self, pin_ingresado: str) -> bool:
        """Verifica si el PIN ingresado es correcto."""
        return self.__pin == pin_ingresado

    def depositar(self, monto: float) -> None:
        """Aumenta el saldo y registra el movimiento."""
        if monto <= 0:
            raise ValueError("El monto a depositar debe ser mayor a cero.")
        self.__saldo += monto
        self.__historial.append(f"Depósito: +B/. {monto:.2f}")

    def retirar(self, monto: float) -> None:
        """Disminuye el saldo si hay fondos suficientes y registra el movimiento."""
        if monto <= 0:
            raise ValueError("El monto a retirar debe ser mayor a cero.")
        if monto > self.__saldo:
            raise ValueError("Fondos insuficientes para realizar el retiro.")
        
        self.__saldo -= monto
        self.__historial.append(f"Retiro: -B/. {monto:.2f}")

    def mostrar_historial(self) -> None:
        """Imprime en pantalla los movimientos realizados."""
        print("\n--- 📄 HISTORIAL DE MOVIMIENTOS ---")
        if not self.__historial:
            print("No has realizado ningún movimiento aún.")
        else:
            for i, movimiento in enumerate(self.__historial, 1):
                print(f"{i}. {movimiento}")
        print("----------------------------------")


class CajeroAutomatico:
    """
    Clase que gestiona el flujo del cajero y la base de datos de usuarios.
    """
    def __init__(self):
        # Diccionario para buscar usuarios por PIN rápidamente O(1) (Módulo 2)
        # En un sistema real, esto vendría de una base de datos
        self.usuarios = {
            "1234": Usuario("Ana", "1234"),
            "5678": Usuario("Luis", "5678", saldo_inicial=2500.0)
        }

    def iniciar_sesion(self) -> Usuario:
        """Solicita el PIN hasta 3 veces. Retorna el objeto Usuario si tiene éxito."""
        intentos = 0
        while intentos < 3:
            pin = input("🔑 Por favor, ingresa tu PIN de 4 dígitos: ")
            
            if pin in self.usuarios:
                print(f"\n✅ ¡Bienvenido(a) de vuelta, {self.usuarios[pin].nombre}!")
                return self.usuarios[pin]
            else:
                intentos += 1
                print(f"❌ PIN incorrecto. Te quedan {3 - intentos} intentos.\n")
                
        print("🚫 Tarjeta bloqueada por demasiados intentos fallidos.")
        return None

    def ejecutar(self) -> None:
        """Bucle principal del cajero (Módulo 1)."""
        print("="*40)
        print("💰 BIENVENIDO AL CAJERO AUTOMÁTICO UIP 💰")
        print("="*40)

        while True: # Bucle para permitir que varios usuarios usen el cajero
            usuario_actual = self.iniciar_sesion()
            
            if usuario_actual is None:
                break # Si falla el PIN, se cierra el programa

            opcion = 0
            # Bucle del menú del usuario
            while opcion != 4:
                print("\n--- MENÚ PRINCIPAL ---")
                print("1. Consultar saldo")
                print("2. Depositar dinero")
                print("3. Retirar dinero")
                print("4. Ver historial")
                print("5. Salir / Cerrar sesión")
                print("----------------------")
                
                try:
                    opcion = int(input("Selecciona una opción (1-5): "))
                    
                    if opcion == 1:
                        print(f"\n💵 Tu saldo actual es: B/. {usuario_actual.saldo:.2f}")
                    
                    elif opcion == 2:
                        monto = float(input("Ingresa el monto a depositar: B/. "))
                        usuario_actual.depositar(monto)
                        print(f"✅ Depósito exitoso. Nuevo saldo: B/. {usuario_actual.saldo:.2f}")
                    
                    elif opcion == 3:
                        monto = float(input("Ingresa el monto a retirar: B/. "))
                        usuario_actual.retirar(monto)
                        print(f"✅ Retiro exitoso. Nuevo saldo: B/. {usuario_actual.saldo:.2f}")
                    
                    elif opcion == 4:
                        usuario_actual.mostrar_historial()
                    
                    elif opcion == 5:
                        print(f"\n👋 Cerrando sesión de {usuario_actual.nombre}. ¡Hasta luego!")
                        opcion = 4 # Rompe el bucle interior para cerrar sesión
                    
                    else:
                        print("⚠️ Opción no válida. Por favor, elige un número del 1 al 5.")
                
                except ValueError as e:
                    # Capturamos si el usuario ingresa letras en lugar de números
                    print(f"❌ Error: Entrada inválida. {e}")
                except Exception as e:
                    print(f"❌ Ocurrió un error inesperado: {e}")


# --- Punto de entrada del programa ---
if __name__ == "__main__":
    cajero = CajeroAutomatico()
    cajero.ejecutar()