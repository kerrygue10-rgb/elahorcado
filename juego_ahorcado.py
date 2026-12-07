print("=== JUEGO DEL AHORCADO ===")
nombre = input("Ingresa tu nombre: ")
print("Hola " + nombre + ", empieza la partida")

palabra_secreta = "python"   
letras_adivinadas = ""       # aqui se guardan las letras correctas
intentos = 6

# ----- 2. Mostrar palabra oculta -----
oculta = ""
for caracter in palabra_secreta:
    oculta = oculta + "_ "
print("Palabra: " + oculta)



# ----- 3, 4 y 5. Ingresar letra, validar letra y actualizar progreso -----
while intentos > 0:
    # 3. Ingresar letra
    letra = input("Ingresa una letra: ")

    # 4. Validar letra
    if letra == "":
        print("No ingresaste ninguna letra")
    elif letra in palabra_secreta:
        print("Bien! La letra esta en la palabra")
        letras_adivinadas = letras_adivinadas + letra
    else:
        intentos = intentos - 1
        print("La letra no esta. Intentos restantes:", intentos)

    # 5. Actualizar progreso (mostrar las letras adivinadas)
    progreso = ""
    for caracter in palabra_secreta:
        if caracter in letras_adivinadas:
            progreso = progreso + caracter + " "
        else:
            progreso = progreso + "_ "
    print("Palabra: " + progreso)

    # Si ya no quedan guiones, la palabra esta completa y salimos del bucle
    if "_" not in progreso:
        break

print("Fin del avance del juego")
