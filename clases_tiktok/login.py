
usuario = input("usuario: ")
contraseña = input("contraseña: ")

print(type(usuario))
print(type(contraseña))

# lógica 
if usuario == "admin" and contraseña == "1234567":
    print(f"ingreso exitoso, bienvenido {usuario} ") 
else:
    print("Usuario o contraseña incorrecta")   