### Ejercicio 8
#1. Obtener solo los numeros primos (divisibles solo por 1 y si mismos)
numeros = [2, 3, 5, 7, 11, 13, 14, 15, 17, 18, 19, 20, 21, 23]
primos = [n for n in numeros if all(n % i != 0 for i in range(2, int(n**0.5) + 1))]
print(f"Primos: {primos}")
