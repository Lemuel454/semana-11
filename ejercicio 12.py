import math

numero = int(input("Introduce un número entero positivo: "))

if numero < 0:
    print("El factorial no existe para números negativos.")
else:
    resultado = math.factorial(numero)
    print(f"El factorial de {numero} es {resultado}")