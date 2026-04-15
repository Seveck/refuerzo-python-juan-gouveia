import random

jugadores = []
historial = []
estadisticas = {}

def registrar_jugadores():
    while True:
        nombre = input("Ingrese nombre del jugador: ")

        if nombre in jugadores:
            print("Nombre repetido")
            continue

        jugadores.append(nombre)

        estadisticas[nombre] = {
            "victorias": 0,
            "piedra": 0,
            "papel": 0,
            "tijera": 0,
            "eliminado": None
        }

        if len(jugadores) >= 4:
            continuar = input("¿Agregar otro? (s/n): ")
            if continuar.lower() != "s":
                break

def determinar_ganador(e1, e2):
    if e1 == e2:
        return 0
    
    if (e1 == "piedra" and e2 == "tijera") or \
       (e1 == "tijera" and e2 == "papel") or \
       (e1 == "papel" and e2 == "piedra"):
        return 1
    else:
        return 2
    
def jugar_enfrentamiento(j1, j2, ronda):
    victorias1 = 0
    victorias2 = 0

    while victorias1 < 2 and victorias2 < 2:
        e1 = input(f"{j1}, elige: ").lower()
        e2 = input(f"{j2}, elige: ").lower()

        if e1 not in ["piedra", "papel", "tijera"] or e2 not in ["piedra", "papel", "tijera"]:
            print("Elección invalida")
            continue

        estadisticas[j1][e1] += 1
        estadisticas[j2][e2] += 1

        resultado = determinar_ganador(e1, e2)

        if resultado == 1:
            victorias1 += 1
        elif resultado == 2:
            victorias2 += 1

    ganador = j1 if victorias1 == 2 else j2
    perdedor = j2 if ganador == j1 else j1

    estadisticas[ganador]["victorias"] += 1
    estadisticas[perdedor]["eliminado"] = ronda

    historial.append([f"Ronda {ronda}", f"{j1} vs {j2}", f"Gano {ganador}"])

    return ganador

def iniciar_torneo():
    ronda = 1
    jugadores_actuales = jugadores.copy()

    while len(jugadores_actuales) > 1:
        print(f"\n--- Ronda {ronda} ---")

        random.shuffle(jugadores_actuales)
        ganadores = []

        i = 0
        while i < len(jugadores_actuales):
            if i == len(jugadores_actuales) - 1:
                print(f"{jugadores_actuales[i]} pasa automaticamente")
                ganadores.append(jugadores_actuales[i])
                break

            j1 = jugadores_actuales[i]
            j2 = jugadores_actuales[i+1]

            ganador = jugar_enfrentamiento(j1, j2, ronda)
            ganadores.append(ganador)

            i += 2

        jugadores_actuales = ganadores
        ronda += 1

    print(f"\nCampeón: {jugadores_actuales[0]}")

def ver_historial():
    for h in historial:
        print(h)

def ver_estadisticas():
    for jugador, datos in estadisticas.items():
        print(f"\n{jugador}")
        print(f"Victorias: {datos['victorias']}")
        print(f"Piedra: {datos['piedra']}")
        print(f"Papel: {datos['papel']}")
        print(f"Tijera: {datos['tijera']}")
        print(f"Eliminado en: {datos['eliminado']}")