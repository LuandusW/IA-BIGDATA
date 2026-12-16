# 4. Filtrar palabras que empiecen por vocal y convertir a mayuscula
palabras = ["ana", "elefante", "uva", "arbol", "oso", "perro", "higo"]

vocales = [p.upper() for p in palabras if p[0] in "aeiou"]
print(f"Vocales en mayusculas: {vocales}");