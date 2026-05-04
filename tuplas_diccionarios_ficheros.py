f_nombres = open('Nombres.txt', 'r', encoding='utf-8')
lista_nombres = [linea.strip() for linea in f_nombres.readlines()]
f_nombres.close()

f_adjetivos = open('Adjetivos.txt', 'r', encoding='utf-8')
lista_temporal_adj = [linea.strip() for linea in f_adjetivos.readlines()]
tupla_adjetivos = tuple(lista_temporal_adj)
f_adjetivos.close()

diccionario_personajes = dict(zip(lista_nombres, tupla_adjetivos))

print("--- LISTA DE NOMBRES ---")
print(lista_nombres)
print(f"Tipo de dato: {type(lista_nombres)}\n")

print(tupla_adjetivos)
print(f"Tipo de dato: {type(tupla_adjetivos)}\n")
 
print("--- DICCIONARIO RESULTANTE ---")
for nombre, adjetivo in diccionario_personajes.items():
    print(f"{nombre} es {adjetivo}")
 
print(f"\nTipo de dato: {type(diccionario_personajes)}")