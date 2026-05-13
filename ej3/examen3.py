
palabra_clave = "Python2026"
palabra = input("INGRESA LA PALABRA CLAVE: ")
while palabra != palabra_clave:
    palabra = input("PALABRA INCORRECTA. INTENTA DE NUEVO: ")
    if palabra == palabra_clave:
        print("acertaste")
