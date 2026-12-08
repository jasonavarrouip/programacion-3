# ==========================================
# PARTE 1: DEFINICIÓN DE FUNCIONES
# ==========================================

def sumar(a: float, b: float) -> float:
    return a + b

def restar(a: float, b: float) -> float:
    return a - b

def multiplicar(a: float, b: float) -> float:
    return a * b

def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b


# ==========================================
# PARTE 2: PROGRAMA PRINCIPAL
# ==========================================

def main():
    # Bucle para que el usuario pueda hacer varias operaciones seguidas
    while True:
        print("\n" + "="*35)
        print("🧮 --- CALCULADORA BÁSICA --- 🧮")
        print("="*35)
        
        # 1. Solicitar los dos números con validación
        while True:
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
                break 
            except ValueError:
                print("❌ Entrada inválida. Por favor, ingresa solo números (usa punto para decimales).\n")

        # 2. Solicitar la operación
        print("\n--- OPERACIONES ---")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        
        opcion = input("Selecciona una opción (1/2/3/4): ")

        # 3. Procesar la opción
        try:
            if opcion == "1":
                print(f"\n✅ Resultado: {num1} + {num2} = {sumar(num1, num2)}")
            elif opcion == "2":
                print(f"\n✅ Resultado: {num1} - {num2} = {restar(num1, num2)}")
            elif opcion == "3":
                print(f"\n✅ Resultado: {num1} * {num2} = {multiplicar(num1, num2)}")
            elif opcion == "4":
                print(f"\n✅ Resultado: {num1} / {num2} = {dividir(num1, num2):.2f}")
            else:
                print("\n❌ Opción no válida. Debes elegir un número del 1 al 4.")
                
        except ValueError as e:
            print(f"\n❌ Error matemático: {e}")

        # Preguntar si desea continuar
        continuar = input("\n¿Deseas hacer otra operación? (s/n): ").lower()
        if continuar != 's':
            print("\n👋 ¡Gracias por usar la calculadora! Saliendo...")
            break # Rompe el bucle while principal


# ==========================================
# PUNTO DE ENTRADA
# ==========================================
if __name__ == "__main__":
    main()
    # ESTA LÍNEA ES CLAVE: Evita que la ventana se cierre de golpe al terminar
    input("\nPresiona ENTER para cerrar esta ventana...") 