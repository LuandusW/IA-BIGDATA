# 3. Crear un conjunto con los caracteres unicos de todas las palabras
palabras = ["ana", "elefante", "uva", "arbol", "oso", "perro", "higo"]

unicos = { c for palabra in palabras for c in palabra}
print(f"Caracteres unicos: {unicos}");