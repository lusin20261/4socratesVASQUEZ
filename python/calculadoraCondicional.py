print("===========================")
print("BIENVENIDO A MI CALCULADORA")
print("===========================")


while True:
    print("")
    print("1. multiplicacion")
    print("2. dividir")
    print("3.suma")
    print("4.resta")
    print("5. Salir")
    print("----------------------------")


    opcion=input("Elige una occión: ")


    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1=int(num1)
        num2=input("Ingresa el segundo número: ")
        num2=int(num2)
        print("El resultado de la multiplicacion es:",num1*num2)



    elif opcion == "2":
        num1=input("Ingresa el primer número: ")
        num1=int(num1)
        num2=input("Ingresa el primer número: ")
        num2=int(num2)
        print ("El resultado de la divicion es:",num1/num2)

    elif opcion == "3":
        num1=input("Ingresa el primer número: ")
        num1=int(num1)
        num2=input("Ingresa el segundo número: ")
        num2=int(num2)
        print ("El resultado de la suma es:",num1+num2)

    elif opcion == "4":
        num1=input("ingresa el primer número: ")
        num1=int(num1)
        num2=input("Ingresa el segundo número: ")
        num2=int(num2)
        print("El resultado de la resta es:",num1-num2)
    elif opcion == "5":     

        print("opcion incorecta inicia nuevamente: ")
        break


    else:
        print("opccion incorrecta. intenta")



print("===========================================")
print("        gracias por escucharme             ")
print("===========================================")