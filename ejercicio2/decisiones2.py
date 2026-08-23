
aprobados = 0
desaprobados = 0

nombre = input("Nombre del alumno: ")
while nombre != "fin":
    nota = float(input("Nota: "))
    if 11 <= nota <= 20:
        print(nombre, "aprobó")
        aprobados += 1
    elif 0 <= nota < 11:
        print(nombre, "reprobó")
        desaprobados += 1
    else:
        print("Dato inválido")
        
    nombre = input("Nombre del alumno: ")
print("\nRegistro terminado")
print("Aprobados:", aprobados)
print(f"Desaprobados {desaprobados}")