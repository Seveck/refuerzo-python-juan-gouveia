import json
import os
from datetime import datetime

RUTA = os.path.join(os.path.dirname(__file__), "cuentas_banco.json")

def cargar_datos():
    try:
        with open(RUTA, "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {}


def guardar_datos(cuentas):
    with open(RUTA, "w") as archivo:
        json.dump(cuentas, archivo, indent=4)

def crear_cuenta(cuentas):
    nombre = input("Nombre completo: ")

    while True:
        pin = input("Ingrese un PIN de 4 dígitos: ")
        if pin.isdigit() and len(pin) == 4:
            break
        print("PIN inválido")

    numero_cuenta = str(len(cuentas) + 1001)

    cuentas[numero_cuenta] = {
        "nombre": nombre,
        "pin": pin,
        "saldo": 0,
        "historial": []
    }

    guardar_datos(cuentas)
    print(f"Cuenta creada. Número: {numero_cuenta}")

def iniciar_sesion(cuentas):
    intentos = 3

    while intentos > 0:
        numero = input("Número de cuenta: ")
        pin = input("PIN: ")

        if numero in cuentas and cuentas[numero]["pin"] == pin:
            print(f"Bienvenido {cuentas[numero]['nombre']}")
            return numero

        intentos -= 1
        print(f"Datos incorrectos. Intentos restantes: {intentos}")

    return None

def consultar_saldo(cuentas, cuenta):
    print(f"Saldo: ${cuentas[cuenta]['saldo']}")


def depositar(cuentas, cuenta):
    while True:
        try:
            monto = float(input("Monto a depositar: "))
            if monto <= 0:
                print("Monto inválido")
                continue
            break
        except ValueError:
            print("Número inválido")

    cuentas[cuenta]["saldo"] += monto

    cuentas[cuenta]["historial"].append({
        "tipo": "deposito",
        "monto": monto,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "saldo": cuentas[cuenta]["saldo"]
    })

    guardar_datos(cuentas)
    print("Depósito realizado")


def retirar(cuentas, cuenta):
    while True:
        try:
            monto = float(input("Monto a retirar: "))
            if monto <= 0:
                print("Monto inválido")
                continue
            break
        except ValueError:
            print("Número inválido")

    if monto > cuentas[cuenta]["saldo"]:
        print("Saldo insuficiente")
        return

    cuentas[cuenta]["saldo"] -= monto

    cuentas[cuenta]["historial"].append({
        "tipo": "retiro",
        "monto": monto,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "saldo": cuentas[cuenta]["saldo"]
    })

    guardar_datos(cuentas)
    print("Retiro realizado")


def transferir(cuentas, cuenta_origen):
    destino = input("Cuenta destino: ")

    if destino not in cuentas:
        print("Cuenta no existe")
        return

    if destino == cuenta_origen:
        print("No puedes transferirte a ti mismo")
        return

    while True:
        try:
            monto = float(input("Monto: "))
            if monto <= 0:
                print("Monto inválido")
                continue
            break
        except ValueError:
            print("Número inválido")

    if monto > cuentas[cuenta_origen]["saldo"]:
        print("Saldo insuficiente")
        return

    cuentas[cuenta_origen]["saldo"] -= monto
    cuentas[destino]["saldo"] += monto

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")

    cuentas[cuenta_origen]["historial"].append({
        "tipo": "transferencia enviada",
        "monto": monto,
        "fecha": fecha,
        "saldo": cuentas[cuenta_origen]["saldo"]
    })

    cuentas[destino]["historial"].append({
        "tipo": "transferencia recibida",
        "monto": monto,
        "fecha": fecha,
        "saldo": cuentas[destino]["saldo"]
    })

    guardar_datos(cuentas)
    print("Transferencia realizada")


def ver_historial(cuentas, cuenta):
    historial = cuentas[cuenta]["historial"]

    if not historial:
        print("No hay movimientos")
        return

    for mov in historial:
        print(mov)