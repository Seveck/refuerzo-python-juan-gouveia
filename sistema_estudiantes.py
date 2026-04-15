estudiantes = []

while True:

    print("Digite que opcion desea ver")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Salir")
    opcion = int(input("Elige: "))

    match opcion:
        case 1:
            nombre = input("Escriba el nombre del estudiante que va a agregar:\n").lower()
            estudiantes.append(nombre)
        case 2:
            buscar = input("Escriba el nombre del estudiante que desea buscar:\n").lower()
    
            if buscar in estudiantes:
                print(f"El/La estudiante {buscar} fue encontrado")
            else:
                print(f"El/La estudiante {buscar} no fue encontrado")
        case 3:
            eliminar = input("Escriba el nombre del estudiante que desea buscar:\n").lower()

            if eliminar in estudiantes:
                print(f"El/La estudiante {eliminar} ha sido eliminado de la lista")
                estudiantes.remove(eliminar)
                print("Estudiantes registrados actualmente:\n")
                for estudiante in estudiantes:
                    print(f"-{estudiante}")
            else:
                print("Error, estudiante no encontrado")
        case 4:
            print("Los estudiantes registrados actualmente son: ")
            for estudiante in estudiantes:
                print(f"-{estudiante}")
        case 5:
            if opcion == 5:
                print("Saliendo...")
                break
        case _:
            print("Error, opcion invalida")