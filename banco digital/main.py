import funciones

cuentas = funciones.cargar_datos()

while True:
    print("\n--- CAMPUSBANK ---")
    print("1. Crear cuenta")
    print("2. Iniciar sesión")
    print("3. Salir")

    opcion = input("Seleccione: ")

    match opcion:
        case "1":
            funciones.crear_cuenta(cuentas)

        case "2":
            cuenta = funciones.iniciar_sesion(cuentas)
                
            if cuenta:
                while True:
                    print("\n--- MENÚ USUARIO ---")
                    print("4. Consultar saldo")
                    print("5. Depositar")
                    print("6. Retirar")
                    print("7. Transferir")
                    print("8. Ver historial")
                    print("9. Cerrar sesión")

                    op = input("Seleccione: ")

                    match op:
                        case "4":
                            funciones.consultar_saldo(cuentas, cuenta)
                        case "5":
                            funciones.depositar(cuentas, cuenta)
                        case "6":
                            funciones.retirar(cuentas, cuenta)
                        case "7":
                            funciones.transferir(cuentas, cuenta)
                        case "8":
                            funciones.ver_historial(cuentas, cuenta)
                        case "9":
                            print()
                            break
                        case _:
                            print("Opción inválida")

        case "3":
            print("Saliendo...")
            break
