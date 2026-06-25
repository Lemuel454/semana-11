
suma_total = 0

print("Por favor, ingresa 10 números:")

for i in range(1, 11):
    numero = float(input(f"Ingresa el número {i}: "))
    suma_total += numero

print(f"\nLa suma total de los 10 números es: {suma_total}")