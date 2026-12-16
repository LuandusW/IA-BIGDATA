#2. Crear un diccionario con {numero: raiz_cuadrada} para numeros > 5
import math
numeros = [2, 3, 5, 7, 11, 13, 14, 15, 17, 18, 19, 20, 21, 23]
raices = {n: round(math.sqrt(n),2) for n in numeros if n > 5}
print(f"Raices: {raices}");