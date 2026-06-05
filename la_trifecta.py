# LA TRIFECTA - Ejercicio de Python


# Usamos un bucle para poder repetir el programa
while True:

    # PASO 1: Pedir un número entero 
    numero = int(input("Ingresá un número entero (0 para salir): "))

    # Si el usuario escribe 0, el programa termina
    if numero == 0:
        print("Saliendo del programa. ¡Chau!")
        break   # "break" corta el bucle while y sale del programa

    # PASO 2: Pedir una palabra o frase y contar sus caracteres
    texto = input("Ingresá una palabra o frase: ")
    cantidad_caracteres = len(texto)    # len() cuenta cuántos caracteres tiene
    print(f"Tu texto tiene {cantidad_caracteres} caracteres.")

    # PASO 3: Calcular el factorial de la cantidad de caracteres
    # El factorial de N es: N x (N-1) x (N-2) x ... x 1
    # Ejemplo: factorial de 4 = 4 x 3 x 2 x 1 = 24

    factorial = 1                           # Empezamos en 1 (base del factorial)
    for i in range(1, cantidad_caracteres + 1):
        factorial = factorial * i           # Vamos multiplicando uno por uno

    print(f"El factorial de {cantidad_caracteres} es: {factorial}")

    # PASO 4: Verificar si el factorial es par o impar 
    # Un número es par si al dividirlo por 2 no sobra nada (resto = 0)
    if factorial % 2 == 0:
        print(f"{factorial} es PAR.")
    else:
        print(f"{factorial} es IMPAR.")

    #  Separador visual entre ejecuciones 
    print("-" * 45)

    # El bucle vuelve al principio y pide el número de nuevo
