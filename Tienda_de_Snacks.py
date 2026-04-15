def ver_productos():
     for producto,precio in productos.items():
        print(f"{producto} -> {precio}")

def agregar_productos():
     producto = input("Que producto desea agregar?\n").lower()
     if producto in productos:
        print("Producto añadido con exito")
        carrito[producto] = productos[producto]
        print("En su carrito se encuentran los siguientes productos:\n")
                    
        for nombre,precio in carrito.items():
            print(f"-{nombre}\n")
        total = sum(carrito.values())
        print(f"Lleva: {total}")
     else:
        print("Error, el producto no se encuentra disponible")

def ver_carrito():
     if not carrito:
        print("Su carrito esta vacio\n")
     else:
        print("Actualmente este es su carrito de compras:\n")
        for nombre,precio in carrito.items():
            print(f"-{nombre} -> {precio}")
        total = sum(carrito.values())
        print(f"El total es de: {total}")

def pagar_salir():
     print("En su carrito hay:\n")
     for nombre,precio in carrito.items():
        print(f"-{nombre} -> {precio}\n")
     total = sum(carrito.values())
     print(f"Tiene un total de: {total}\n")
     confirmacion = input("Desea pagar? si/no\n").lower()
     if confirmacion == "si":
         print(f"El total pagado fue de: {total}")
         print("Gracias por su compra")
         return True
     else:
         print("No se efectuo la compra")

carrito = {}
productos = {
    "papas": 2500,
    "gaseosa": 3000,
    "galletas": 1800,
    "chocolate": 2200,
    "jugo": 2800
}

while True:
    print("1. Ver productos disponibles")
    print("2. Agregar productos al carrito")
    print("3. Ver carrito de compras")
    print("4. Pagar y salir")
    print("5. Salir sin pagar")
    opcion = int(input("Digite que opcion desea escoger:\n"))

    match opcion:
        case 1:
            ver_productos()
        case 2:
            agregar_productos()
        case 3:
            ver_carrito()
        case 4:
            if pagar_salir():
                break
        case 5:
            print("Nada fue pagado")
            break
        case _:
            print("Error, opcion invalida")