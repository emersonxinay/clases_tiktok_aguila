opcion = int(input("""
===== MENÚ =====
1. Saludar
2. Mostrar fecha
3. Salir

Seleccione: 
"""))

match opcion:
    case 1:
        print("Hola, bienvenido")

    case 2:
        print("Hoy estamos aprendiendo Python")

    case 3:
        print("Programa terminado")

    case _:
        print("Opción incorrecta")