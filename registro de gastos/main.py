import funciones

gastos = funciones.cargar_gastos()

while True:
    print(
        "Digite la opcion que quiere\n"
        "1. Registrar un nuevo gasto\n"
        "2. Ver todos los gastos\n"
        "3. ver total gastado\n"
        "4. Buscar gastos por categoria\n"
        "5. Salir"
    )
    opcion = int(input("Digite su opcion:\n"))

    match opcion:
        case 1:
            funciones.registrar_gasto(gastos)
        case 2:
            funciones.ver_gastos(gastos)
        case 3:
            funciones.total_gastado(gastos)
        case 4:
            funciones.buscar_por_categoria(gastos)
        case 5:
            if opcion == 5:
                print("Saliendo...")
                break
        case _:
            print("Error, opcion incorrecta")