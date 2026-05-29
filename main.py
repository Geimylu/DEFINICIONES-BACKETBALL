meme_dict = {
    "AND ONE": "Cuando anotan una canasta sufriendo una falta y te dan un tiro libre adicional",
    "CHALLENGE": "La revision en video que pide el entrenador para reclamar una decision arbitral",
    "ALLEY OOP": "Un pase colgado cerca del aro para que un compañero la hunda en el aire",
    "FADEAWAY": "Un tiro saltando hacia atras para alejarse del defensor y evitar que lo tapen",
    "CROSSOVER": "Un cambio de mano muy rapido por delante para romper la cadera del defensa",
    "PICK AND ROLL": "Una jugada de estrategia donde un jugador hace un bloqueo y luego corre hacia el aro"
}

print("Hola! Bienvenido al diccionario de baloncesto avanzado.")

# Bucle simple para preguntar 5 veces
for i in range(5):
    
    # Tal cual viene en tu ficha (Punto 2)
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    
    # Tal cual viene en tu ficha (Punto 3)
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("No se encuentra la palabra")

print("Fin del programa.")
