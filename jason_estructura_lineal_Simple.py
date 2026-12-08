# ============================================
# HISTORIA DEL PROTAGONISTA
# Programa que recopila datos y construye una historia
# ============================================

# ---------- DATOS BÁSICOS (obligatorios) ----------
nombre = input("¿Cuál es tu nombre? ")
edad = input("¿Cuántos años tienes? ")
ciudad = input("¿En qué ciudad vives? ")

# ---------- DATOS EXTRA (aportes del grupo) ----------
profesion = input("¿A qué te dedicas o qué estudias? ")
comida_favorita = input("¿Cuál es tu comida favorita? ")
lugar_sonado = input("¿Cuál es el lugar que más sueñas con visitar? ")
mascota = input("¿Qué animal te gustaría tener como mascota? ")
hobby = input("¿Cuál es tu pasatiempo favorito? ")

# ---------- SALIDA: HISTORIA PERSONALIZADA ----------
print("")
print("==================================================")
print("        LA HISTORIA DE " + nombre.upper())
print("==================================================")
print("")
print("¡Hola, " + nombre + "! Tienes " + edad + " años y vives en " + ciudad + ".")
print("")
print("Dicen que " + nombre + " es una persona muy curiosa.")
print("Actualmente se dedica a: " + profesion + ".")
print("Cada mañana, antes de empezar el día, disfruta de su hobby favorito: " + hobby + ".")
print("Su comida favorita es " + comida_favorita + ", y jamás la cambiaría por nada.")
print("Sueña con viajar algún día a " + lugar_sonado + ", donde imagina mil aventuras.")
print("Y cuando por fin tenga su propia casa, le encantaría compartirla con un " + mascota + ".")
print("")
print("Así es la vida de " + nombre + ": una historia llena de sueños, sabores y")
print("aventuras que apenas comienza en " + ciudad + " a sus " + edad + " años.")
print("")
print("==================================================")
print("               FIN DE LA HISTORIA")
print("==================================================")