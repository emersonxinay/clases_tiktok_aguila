# datos de entrada 
edad = int(input("Ingrese su edad: "))
print(type(edad))
if edad >= 18 and edad <= 115:
    print("ingreso a la sala general (adulto)")
elif edad >=14 and  edad <= 17:
    print("ingreso a la sala general (Juvenil)")
elif edad < 14 and edad >= 0:
    print("Entrada denegada ")
else:
    print("Dato invalido")