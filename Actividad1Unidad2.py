# Alumno : Javier Aguirre
"""
Ejercicio 1 
Pedir el ingreso por teclado de 3 valores numéricos entre 1 y 10 correspondientes a las 
notas de un alumno. 
En base al promedio final de las tres notas, mostrar un mensaje por pantalla que indique si 
el alumno promociona la materia (nota final 7,8,9 o 10), debe rendir final (nota final 4,5 o 
6) o recursa (nota 1,2,3).
"""
nota1 = float(input("Ingrese la primera nota (entre 1 y 10): "))
nota2 = float(input("Ingrese la segunda nota (entre 1 y 10): "))
nota3 = float(input("Ingrese la tercera nota (entre 1 y 10): "))
promedio = (nota1 + nota2 + nota3) / 3
if (promedio >= 7):
    print("El alumno promociona la materia.")
elif (promedio >= 4) :
    print("El alumno debe rendir final.")
else :
    print("El alumno recursa.")

"""
Ejercicio 2 
Solicitar por teclado la cantidad de partidos ganados, empatados y perdidos de un 
determinado club de fútbol. Calcular y mostrar el puntaje final sabiendo que cada partido 
ganado le otorga 3 puntos, cada partido empatado 1 punto y ningún punto por cada 
partido perdido.
"""

partidos_ganados = int(input("Ingrese la cantidad de partidos ganados: "))
partidos_empatados = int(input("Ingrese la cantidad de partidos empatados: "))
partidos_perdidos = int(input("Ingrese la cantidad de partidos perdidos: "))
puntaje_final = (partidos_ganados * 3) + (partidos_empatados * 1) + (partidos_perdidos * 0)
print("El puntaje final del club es:", puntaje_final)
"""
Ejercicio 3 
Solicitar por teclado el ingreso de un número entero. 
Asignar dicho número a una variable, transformarla a coma flotante y mostrarla por 
pantalla (valor y tipo de variable).
"""
numero_entero = int(input("Ingrese un número entero: "))
numero_flotante = float(numero_entero)
print("El número en coma flotante es:", numero_flotante)
print("El tipo de la variable es:", type(numero_flotante))

"""
Ejercicio 4 
Desarrollar un programa que solicite al usuario los lados de un rectángulo y calcule su 
perímetro y su superficie. 
Informar ambos resultados por pantalla.
"""
alto = float(input("Ingrese el valor del alto del rectángulo: "))
ancho = float(input("Ingrese el valor del ancho del rectángulo: "))
perimetro = 2 * (alto + ancho)
superficie = alto * ancho
print("El perímetro del rectángulo es:", perimetro)
print("La superficie del rectángulo es:", superficie)