nombre = input("Introduce tu nombre y apellidos: ")
# Mientras no esté en formato título (Ej: Juan Pérez García)
while nombre != nombre.title():
    print("Error. Debes escribirlo correctamente (formato título).")
    nombre = input("Introduce tu nombre y apellidos: ")
print("Nombre correcto:", nombre)