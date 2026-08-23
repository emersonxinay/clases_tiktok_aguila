# Simulación de Transferencias y Límite Diario
def ejecutar_billetera():
    saldo = 2000.0
    limite_diario = 500.0
    total_enviado_hoy = 0.0
    activo =  True 

    print("=== BILLETERA DIGITAL ===")
    print(f"Saldo inicial: $ {saldo} ")
    print(f"Límite diario: $ {limite_diario}  ")

    while activo:
        print("----------------------------")
        monto = int(input("Monto a transferir o (0 para salir): "))
        if monto == 0 :
            activo = False
            print("Cerrando sesión")
        elif monto < 0:
            print("Error: El monto no puede ser negativo.")

        elif monto   > saldo :
            print(f"Error: Saldo insuficiente. Tienes $ {saldo}")

        elif (total_enviado_hoy + monto) > limite_diario:
            restante_limite = limite_diario  - total_enviado_hoy
            print(f"Error: Supera el límite diario. Solo puedes enviar hasta ${restante_limite}")

        else:
            saldo = saldo - monto
            total_enviado_hoy = total_enviado_hoy + monto
            print(f"¡Tranferencia exitosa!")
            print(f"Nuevo saldo: $ {saldo}")
            print(f"Enviado hoy acumulado: {total_enviado_hoy} ")
    

    print("=== RESUMEN FINAL ===")
    print(f"Saldo restante: {saldo} ")
    print(f"Total tranferido en el día: {total_enviado_hoy} ")



ejecutar_billetera()
        

        






