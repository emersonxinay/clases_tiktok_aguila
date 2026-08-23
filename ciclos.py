# aprendiendo ciclo for con la función range 
# for x in range(100):
#     print("bienvenido al curso de águila ")

# con 2 parametros
# for y in range(-4, 10):
#     print(y)

# # range con 3 parametros
# for t in range(5, 15, 3):
#     print(t)



# Cadenas
# for letra in "Python":
#     print(letra)

# # Tuplas y Conjuntos (sets)
# for elemento in [{1, 2, 3}, 2]:
#     print(elemento)

usuario = {"nombre": "Ana", "rol": "Admin", "edad": 28}

# Solo claves (comportamiento por defecto)
for clave, valor in usuario.items():
    print(clave, valor)

# # Solo valores
# for valor in usuario.values():
#     print(valor)

# # Clave y valor simultáneamente (desempaquetado de tuplas)
# for clave, valor in usuario.items():
#     print(f"{clave} -> {valor}")