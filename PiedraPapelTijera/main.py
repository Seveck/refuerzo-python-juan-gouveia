import funciones

while True:
    print("\n1. Registrar jugadores")
    print("2. Iniciar torneo")
    print("3. Ver historial")
    print("4. Ver estadísticas")
    print("5. Salir")

    opcion = int(input("Seleccione: "))
    
    match opcion:
        case 1:
            funciones.registrar_jugadores()
        case 2:
            funciones.iniciar_torneo()
        case 3:
            funciones.ver_historial()
        case 4:
            funciones.ver_estadisticas()
        case 5:
            print("Saliendo...")
            break
        case _:
            print("Error, opcion invalida")