nombre=input("Escribe tu nombre: ")
print("Hola",nombre.capitalize(),"bienvenido a: HUYE DE INMACULADA")
print("Recuerda que las decisiones que elijas, te llevarán al siguiente paso para ganar, o para que Inmaculada te ponga un parte.")
input("Presiona ENTER para empezar a jugar.")
print("Te comento, estás en clase de tecnología y quieres ir al aseo.")
decision1=input("Le pides las llaves del baño a Álvaro? (si/no): ")
if decision1=="si":
    decision2=input("Álvaro te da la llave, y subes al baño. Elige a que baño vas: \n 1.Baño con un chico fumando \n 2.Baño con caca en la pared \n 3.Baño normal\n")
    if decision2 == "1" or decision2 == "2":
        decision3=input("Se lo comentas a jefatura? (si/no): ")
        if decision3=="si":
            print("Se lo cuentas a la Doña Inmaculada, y vuelves a clase y prosigues con tu vida. \n !HAS GANADO, HAS EVITADO EL PARTE¡")
        elif decision3=="no":
            print("Inmaculada revisa las cámaras y se piensa que la has liado en el baño, por lo que opta por ponerte un parte. \n FIN")
        else:
            print("No has respondido bien a la pregunta así que Inmaculada te pone un parte. FIN")
    elif decision2 == "3":
        decision4=input("Parece que está vacío, podrías liarla un poco y pasartelo bien. \n 1.Te lo pasas pipa y defecas en el suelo \n 2.Eres un tío aburrido y defecas dentro de la taza del bater.\n 3.")
        if decision4=="1":
            print("Te lo pasas muy bien, pero Inmaculada revisa las cámaras, y además de poner un parte a las 10 personas que entraron esa hora, te pegan una paliza y mueres. FIN")
        elif decision4=="2":
            print("Eres un tío aburrido y no pasa nada. Pero consigues evitar a Inmaculada")
        else:
            print("No has respondido bien a la pregunta así que Inmaculada te pone un parte. FIN")
elif decision1=="no":
    print("Te meas en clase, y viene Inmaculada y te pone un parte. FIN")
else:
    print("No has respondido bien a la pregunta así que Inmaculada te pone un parte. FIN")