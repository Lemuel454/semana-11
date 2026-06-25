suma_notas = 0
cantidad_notas = 5

for i in range(1, cantidad_notas + 1):
    nota = float(input(f"Introduce la nota número {i}: "))
    suma_notas += nota  

promedio = suma_notas / cantidad_notas

print(f"\nEl promedio final de las {cantidad_notas} notas es: {round(promedio, 2)}")