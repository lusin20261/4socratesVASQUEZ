print("===========================")
print("BIENVENIDO A MI CALCULADORA")
print("===========================")


while True:
    print("")
    print("1. multiplicacion")
    print("2. dividir")
    print("3. Salir")
    print("----------------------------")


    opcion=input("Elige una occión: ")


    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1=int(num1)
        num2=input("Ingresa el segundo número: ")
        num2=int(num2)
        print("El resultado de la multiplicacion:",num1*num2)



    elif opcion == "2":
        num1=input("Ingresa el primer número: ")
        num1=int(num1)
        num2=input("Ingresa el primer número: ")
        num2=int(num2)
        print ("El resultado de la divicion:",num1/num2)

    elif opcion == "3":     

        print("opcion incorecta inicia nuevamente: ")
        break


    else:
        print("opccion incorrecta. intenta")



print("===========================================")
print("        gracias por escucharme             ")
print("===========================================")