n1=float(input("Elige el primer número: "))
n2=float(input("Elige el segundo número: "))
print("********MENU******** \n 1.Suma \n 2.Resta \n 3.Multiplicación \n 4.División \n******************** ")

opcion=int(input("Elige una opción entre el 1 y el 4: "))

if opcion==1:
    print("La suma de",n1,"y",n2,"es",n1+n2)
elif opcion==2:
    print("La resta de",n1,"y",n2,"es",n1-n2)
elif opcion==3:
    print("El producto de",n1,"y",n2,"es",n1*n2)
elif opcion==4:
    print("La division de",n1,"entre",n2,"es",n1/n2)
else:
    print("ERROR, hay que introducir un número entre el 1 y el 4.")