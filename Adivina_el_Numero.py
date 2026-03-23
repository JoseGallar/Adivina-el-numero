import random
numero_aleatorio = random.randint(1,10)

print("=================================================")
print("\t\tADIVINA EL NUMERO")
print("=================================================")

while True:
    numero_selecionado = int(input("Adivina el numero del 1 - 10: "))
    if numero_selecionado > numero_aleatorio:
        print("El numero es menor.")
    elif numero_selecionado < numero_aleatorio:
        print("El numero es mayor.")
    else:
        print("=================================================")
        print("\t\tFelicidades, acertaste")
        print("=================================================")
        break