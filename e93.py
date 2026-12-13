import time
import os
import random

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

# Colores ANSI para la terminal
VERDE = "\033[92m"
ROJO = "\033[91m"
DORADO = "\033[93m"
BLANCO = "\033[97m"
CIAN = "\033[96m"
RESET = "\033[0m"

def estrella_explosiva():
    limpiar()
    
    # Fase 1: Una pequeña estrella titila en el centro
    for i in range(4):
        limpiar()
        simbolo = f"{DORADO}*{RESET}" if i % 2 == 0 else f"{BLANCO}✦{RESET}"
        print("\n" * 6 + " " * 20 + simbolo)
        time.sleep(0.35)

    # Fase 2: La estrella crece antes de explotar
    fases = [
        [
            "        .        ",
            "      . * .      ",
            "    . * ✦ * .    ",
            "      . * .      ",
            "        .        ",
        ],
        [
            "   \\    |    /   ",
            "    \\ . * . /    ",
            "  --- * ✸ * ---  ",
            "    / . * . \\    ",
            "   /    |    \\   ",
        ],
        [
            " ✧   *  |  *   ✦ ",
            "   \\  . ✵ .  /   ",
            " * ===  ☀  === * ",
            "   /  . ✵ .  \\   ",
            " ✦   *  |  *   ✧ ",
        ],
    ]

    for cuadro in fases:
        limpiar()
        print("\n" * 4)
        for linea in cuadro:
            color = random.choice([DORADO, BLANCO, CIAN])
            print(" " * 12 + color + linea + RESET)
        time.sleep(0.25)

    # Fase 3: Explosión de destellos aleatorios
    destellos = ["*", "✦", "✧", "·", "✵", "❄", "✨"]
    colores = [DORADO, ROJO, VERDE, CIAN, BLANCO]

    for _ in range(5):
        limpiar()
        print("\n" * 2)
        for _ in range(9):
            linea = ""
            for _ in range(42):
                if random.random() < 0.22:
                    linea += random.choice(colores) + random.choice(destellos) + RESET
                else:
                    linea += " "
            print(linea)
        time.sleep(0.22)

    # Fase 4: Mensaje final
    limpiar()
    print(f"""
{DORADO}        *     ✦      *     ✧      *{RESET}
{VERDE}            /\\
           /  \\
          / {ROJO}●{VERDE}  \\
         /  {DORADO}★{VERDE}   \\
        /  {ROJO}●{VERDE}   {CIAN}●{VERDE} \\
       /__________\\
           ||||{RESET}

{ROJO}   ¡MERRY CHRISTMAS / ¡FELIZ NAVIDAD! 🎄{RESET}
{BLANCO}   Que esta estrella ilumine tus días
   con salud, paz y muchos éxitos nuevos.{RESET}
{DORADO}        ✧     *      ✦     *      ✧{RESET}
""")

if __name__ == "__main__":
    estrella_explosiva()
