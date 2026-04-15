import json
import os

ruta = os.path.join(os.path.dirname(__file__), "datos_gastos.json")

def cargar_gastos():
    try:
        with open(ruta, "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []
    
def guardar_datos(datos):
    with open(ruta, "w") as archivo:
        json.dump(datos, archivo, indent=4)

def registrar_gasto(datos):
    descripcion = input("Escriba la descripcion del gasto\n")
    categoria = input("Escriba la categoria del gasto\n").lower()
    
    while True:
        try:
            monto = float(input("Escriba el monto del gasto\n"))
            if monto <= 0:
                print("Error, monto invalido")
                continue
            else:
                break
        except ValueError:
            print("Error, digite un numero valido")
    
    gasto_agregar = {
        "descripcion": descripcion,
        "categoria": categoria,
        "monto": monto
    }

    datos.append(gasto_agregar)
    guardar_datos(datos)

    print("Gasto registrado correctamente")

def ver_gastos(datos):
    if not datos:
        print("No hay gastos registrados")
        return

    for i, gasto in enumerate(datos, 1):
        print(f"{i}. {gasto["descripcion"]} - {gasto["categoria"]} - ${gasto["monto"]}")
    print("")

def total_gastado(datos):
    total = sum(gasto["monto"] for gasto in datos)
    print(f"Total gastado: ${total}")

def buscar_por_categoria(datos):
    categoria_buscar = input("Ingrese la categoria a buscar\n").lower()
    total = 0
    encontrados = False

    for gasto in datos:
        if gasto["categoria"] == categoria_buscar:
            print(f"{gasto["descripcion"]} - ${gasto["monto"]}")
            total += gasto["monto"]
            encontrados = True

    if encontrados:
        print(f"Subtotal: ${total}")
    else:
        print("No se encontraron gastos en esa categoria")