edad=int(input("Ingresa tu edad: "))
if edad > 0:
    if edad >= 18:
        print("Acceso concedido al sistema")
    else:
        print("Acceso Denegado")
else:
    print("Edad no valida")