# 1. Lista con al menos 5 nombres de personas
nombres = ["Ana", "Luis", "Carlos", "María", "Sofía"]

# 2. Diccionario: clave = nombre, valor = edad
edades = {
    "Ana": 30,
    "Luis": 25,
    "Carlos": 40,
    "María": 35,
    "Sofía": 28
}

# 3. Solicitar al usuario que ingrese un nombre
nombre_buscado = input("Ingresa un nombre: ")

# 4. Condicional: verificar si el nombre existe en el diccionario
if nombre_buscado in edades:
    print(f"{nombre_buscado} tiene {edades[nombre_buscado]} años.")
else:
    print(f"La persona '{nombre_buscado}' no fue encontrada.")