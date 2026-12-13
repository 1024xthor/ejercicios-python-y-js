# coach.py

def coach_motivacional(day_number):

    print("🔥 ACTIVANDO MODO GUERRERO 🔥")

    nombre = input("¿Cuál es tu nombre? ")
    print("Bienvenido,", nombre)
    print("Hoy no entrenas por obligación...")
    print("Entrenas porque decidiste ser más fuerte.")

    user_state = input("¿Cómo está tu energía hoy? (seguro / fuerte / fallo): ").lower()

    if user_state == "seguro":
        return f"Hoy es el día {day_number}. Confía en tu proceso. Vas firme."

    elif user_state == "fuerte":
        return f"Día {day_number}. Esto ya no es motivación… es identidad."

    elif user_state == "fallo":
        return f"No perdiste. Aprendiste. Mañana vuelves más fuerte. Día {day_number} te espera."

    else:
        return "Disciplina supera motivación. Entrena aunque no tengas ganas."


# Ejecutar coach
if __name__ == "__main__":
    mensaje = coach_motivacional(day_number=1)
    print("\n" + mensaje)
