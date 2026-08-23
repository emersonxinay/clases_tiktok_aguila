alumnos = []

nombre = input("Nombre del alumno: ")

while nombre != "fin":
    alumnos.append(nombre)
    nombre = input("Nombre del alumno: ")

print("\nAlumnos registrados:")

for alumno in alumnos:
    print(f"Bienvenido al curso de aguila -python - github {alumno} ")

print("Registro terminado")