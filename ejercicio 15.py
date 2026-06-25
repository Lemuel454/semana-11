entrada = input("Introduce un número entero positivo: ")

if not entrada.isdigit():
    print("¡Error! Por favor, introduce un número entero válido y positivo.")
else:
    suma_digitos = 0
    
    for caracter in entrada:
        suma_digitos += int(caracter)
        
    print(f"La suma de los dígitos de {entrada} es: {suma_digitos}")