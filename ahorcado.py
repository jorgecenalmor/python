import os
 
# Definición de colores
RESET = "\033[0m"
ROJO = "\033[1;31m"
VERDE = "\033[1;32m"
AMARILLO = "\033[1;33m"
AZUL = "\033[1;34m"
CIAN = "\033[1;36m"
MAGENTA = "\033[1;35m"
 
# FUNCIONES
 
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')
 
def pintarBanner(tipo):
    if tipo == "inicio":
        # Usamos CIAN para el banner principal
        print(CIAN + r"""
      _______      _    _     _   ___  ____  ____    _    ____   ___  
     |/      |    / \  | |___| | / _ \ |  _ \ / ___|  / \  |  _ \ / _ \
     |      (_)  / _ \ |  ___  || | | || |_) | |     / _ \ | | | | | | |
     |      /|\ / ___ \| |   | || |_| ||  _ <| |___ / ___ \| |_| | |_| |
     |       | /_/   \_\_|   |_| \___/ |_| \_\\____/_/   \_\____/ \___/
     |      / \
     |                               JUEGO EN PYTHON
  ___|___  
""" + RESET)
 
def pintarAhorcado(fallos):
    dibujos = [
        "",
        "O",
        "O\n|",
        "O\n/|",
        "O\n/|\\",
        "O\n/|\\\n/",
        "O\n/|\\\n/ \\"
    ]
    # El ahorcado se pone en rojo cuando hay más de 4 fallos
    color_dibujo = AMARILLO if fallos < 4 else ROJO
    print(color_dibujo + dibujos[fallos] + RESET)
 
def mostrarEstadoPartida(guiones, intentos, letras_usadas):
    print(AZUL + "\nPALABRA A ADIVINAR:" + RESET)
    print(VERDE + " ".join(guiones) + RESET)
    print(f"\nINTENTOS: {AMARILLO}{intentos}{RESET}")
    print(f"LETRAS USADAS: {MAGENTA}{' '.join(letras_usadas)}{RESET}")
    pintarAhorcado(intentos)
 
def pedirIntento(nombre):
    letra = input(f"{CIAN}{nombre}{RESET}, introduce una letra: ").upper()
 
    if len(letra) != 1 or not letra.isalpha():
        print(ROJO + "(!) Introduce solo una letra válida" + RESET)
        return None
 
    return letra
 
def bannerVictoria(nombre):
    print(VERDE + "\n" + "="*30)
    print(f"GANADOR: {nombre}")
    print("="*30 + RESET)
 
# INICIO
 
pintarBanner("inicio")
input("Pulsa ENTER para continuar...")
limpiar_pantalla()
 
nombre1 = "USUARIO1"
nombre2 = "USUARIO2"
 
decision_menu = ""
 
while decision_menu != "3":
    menu = f"""
{AZUL}**********************************************************{RESET}
Jugador 1: {VERDE}{nombre1}{RESET}
Jugador 2: {VERDE}{nombre2}{RESET}
 
1. Cambiar nombre del jugador 1
2. Cambiar nombre del jugador 2
3. {VERDE}Empezar juego{RESET}
{AZUL}**********************************************************{RESET}
 
ELIGE UNA OPCIÓN: """
    print(menu)
    decision_menu = input()
 
    if decision_menu == "1":
        nombre1 = input("Nuevo nombre jugador 1: ").upper()
    elif decision_menu == "2":
        nombre2 = input("Nuevo nombre jugador 2: ").upper()
 
    limpiar_pantalla()
 
# JUEGO
 
print(f"{CIAN}{nombre1}{RESET}, escribe la palabra:")
palabra = input("> ").upper()
limpiar_pantalla()
 
guiones = ["_"] * len(palabra)
intentos = 0
MAX_INTENTOS = 6
letras_usadas = []
 
while "_" in guiones and intentos < MAX_INTENTOS:
    mostrarEstadoPartida(guiones, intentos, letras_usadas)
    letra = pedirIntento(nombre2)
 
    if letra is None:
        continue
 
    if letra in letras_usadas:
        print(AMARILLO + "Ya usaste esa letra" + RESET)
        continue
 
    letras_usadas.append(letra)
 
    if letra in palabra:
        print(VERDE + "¡Acierto!" + RESET)
        for i in range(len(palabra)):
            if palabra[i] == letra:
                guiones[i] = letra
    else:
        print(ROJO + "¡Fallo!" + RESET)
        intentos += 1
 
    limpiar_pantalla()
 
# FINAL
 
mostrarEstadoPartida(guiones, intentos, letras_usadas)
 
if "_" not in guiones:
    bannerVictoria(nombre2)
else:
    print(ROJO + "\n--- AHORCADO COMPLETO ---" + RESET)
    print(f"La palabra era: {VERDE}{palabra}{RESET}")
    bannerVictoria(nombre1)
 
input(f"\n{AZUL}Pulsa ENTER para salir...{RESET}")