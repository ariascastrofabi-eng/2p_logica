salario_base=float(input("Ingresa tu salario base: "))
año_antiguedad=float(input("Ingresa tu antiguedad: "))

if año_antiguedad > 10 or salario_base < 2500:
    salario=salario_base*0.20
    bono=salario+salario_base
    print("el bono es:",salario)
    print("su salario con bono de 20 es: ",bono)
elif (año_antiguedad >=5 and año_antiguedad <=10)and(salario_base>= 2500 and salario_base <= 5000):
    salario2=salario_base*0.10
    bono2=salario_base+salario2
    print("el bono es: ",salario2)
    print("el salario con bono 10 es: ",bono2)
else:
    salario3=salario_base*0.05
    bono3=salario_base+salario3
    print("el bono es de: ",salario3)
    print("el salario de 5 es:",bono3)