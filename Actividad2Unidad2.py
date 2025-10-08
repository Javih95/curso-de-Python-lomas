#Alumno: Javier Aguirre
"""
Ejercicio 1 
Si creamos tres listas. La primera contiene 4 números, la segunda contiene 5 letras y en la 
tercera le cargamos como elementos las dos listas anteriores. 
¿Cuántos elementos contendrá la tercera lista? Demostrar mediante un breve código.
"""
def ejercicio1():
    lista_numeros = [1, 2, 3, 4]
    lista_letras = ['a', 'b', 'c', 'd', 'e']
    lista_tercera = [lista_numeros, lista_letras]
    print("La tercera lista contiene", len(lista_tercera), "elementos.")

"""
Ejercicio 2 
Escribir un programa que pida ingresar un número entero mayor que cero por teclado. 
Verificar si el número ingresado es múltiplo de 2, 3, 4, 5, 6, 7,8 o 9. 
Armar una lista con los números encontrados (por ejemplo, si el número ingresado es 
múltiplo de 3,6 y 7, armamos una lista que contenga estos tres números). 
Mostrar la lista por pantalla, ordenada de mayor a menor. 
En caso de que el número ingresado no sea múltiplo de estos números, mostrar por 
pantalla el mensaje “No se encontraron divisores exactos”.
"""
def ejercicio2():
    try:
        numero = int(input("Ingrese un número entero mayor que cero: "))

        if numero <= 0:
            print("El número debe ser mayor que cero.")
        else:
            multiplos = []
            for i in range(2, 10):
                if numero % i == 0:
                    multiplos.append(i)

            if multiplos:
                multiplos.sort(reverse=True)
                print("El número es múltiplo de:", multiplos)
            else:
                print("No se encontraron divisores exactos.")

    except ValueError:
        print("Error: debe ingresar un número entero válido.")
"""
Ejercicio 3 
Pedirle al usuario que ingrese dos números enteros por teclado y contar cuantos números 
pares hay entre ambos valores ingresados.
"""
def ejercicio3():
    try:
        num1 = int(input("Ingrese el primer número entero: "))
        num2 = int(input("Ingrese el segundo número entero: "))
        pares =[]
        if num1 > num2:
            num1, num2 = num2, num1

        contador_pares = 0
        for numero in range(num1, num2 + 1):
            if numero % 2 == 0:
                contador_pares += 1
                pares.append(numero)
        print("Cantidad de números pares entre", num1, "y", num2, ":", contador_pares)
        print("Números pares:", pares)
    except ValueError:
        print("Error: debe ingresar números enteros válidos.")

"""
Ejercicio 4 
Escribir un programa que permita al usuario ingresar por teclado tantos números enteros 
como desee. Cuando no quiera ingresar más números, deberá ingresar el cero. 
A continuación, determinar cuál de los números ingresados es el mayor y cuál es el menor. 
Mostrar ambos por pantalla.
"""
def ejercicio4():
    try:    
        numeros = []
        while True:
            numero = int(input("Ingrese un número entero (0 para finalizar): "))
            if numero == 0:
                break
            numeros.append(numero)

        if numeros:
            mayor = max(numeros)
            menor = min(numeros)
            print("El número mayor es:", mayor)
            print("El número menor es:", menor)
        else:
            print("No se ingresaron números.")
    except ValueError:
        print("Error: debe ingresar números enteros válidos.")
"""
Ejercicio 5 
del ingreso”. 
Escribir un programa que permita el ingreso por teclado de palabras, tantas como el 
usuario desee. Para finalizar el ingreso, el usuario deberá ingresar la siguiente frase: “Fin 
Una vez finalizado el ingreso, mostrar por pantalla, la cantidad de letras ingresadas en total y la cantidad de cada vocal.
"""
def ejercicio5():
    try:
        palabras = []
        while True:
            palabra = input("Ingrese una palabra (o 'Fin del ingreso' para finalizar): ")
            if palabra == "Fin del ingreso":
                break
            palabras.append(palabra)

        texto_completo = ''.join(palabras).lower()
        total_letras = len(texto_completo)
        conteo_vocales = {vocal: texto_completo.count(vocal) for vocal in 'aeiou'}

        print("Cantidad total de letras ingresadas:", total_letras)
        for vocal, cantidad in conteo_vocales.items():
            print(f"Cantidad de '{vocal}':", cantidad)
    except Exception as e:
        print("Ocurrió un error:", e)  

# Menú
while True:
    print("   MENÚ DE EJERCICIOS")
    print("1 - Ejercicio 1")
    print("2 - Ejercicio 2")
    print("3 - Ejercicio 3")
    print("4 - Ejercicio 4")
    print("5 - Ejercicio 5")
    print("0 - Salir")
    
    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            ejercicio1()
        case "2":
            ejercicio2()
        case "3":
            ejercicio3()
        case "4":
            ejercicio4()
        case "5":
            ejercicio5()
        case "0":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        case _:
            print("Opción inválida. Intente nuevamente.")