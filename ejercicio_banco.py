import json
import os

cuentas = {}

class Cuenta_bancaria:
    def __init__(self, usuario, contrasena):
        self.usuario = usuario
        self.contrasena = contrasena
        self.saldo = 0
#Ver saldo
    def mostrar_saldo(self):
        print(f"{self.usuario} tiene un saldo de {self.saldo}€")
#Depositar
    def deposito(self):
        monto = float(input("Ingrese la cantidad que desea depositar: "))
        self.saldo += monto
        print(f"Se depositó el importe de {monto}€")
        self.mostrar_saldo()
#Retirar
    def retirar(self):
        monto = float(input("Ingrese la cantidad que desea retirar: "))
        if self.saldo >= monto:
            self.saldo -= monto
            print(f"Se retiró {monto}€")
            self.mostrar_saldo()
        else:
            print("No se dispone de saldo suficiente para realizar la operación")
#Transferir
    def transferir(self):
        cuentaDestino = input("Ingrese el nombre de la persona a la cual desea transferir: ")
        if cuentaDestino not in cuentas:
            print("La cuenta destino no existe.")
            return
        monto = float(input("Ingrese la cantidad que desea transferir: "))
        if self.saldo >= monto:
            self.saldo -= monto
            cuentas[cuentaDestino].saldo += monto
            print(f"Se transfirieron {monto}€ a {cuentaDestino}")
            self.mostrar_saldo()
        else:
            print("No tiene saldo suficiente para realizar la transferencia.")

#Cargar cuentas
def cargar_cuentas():
    global cuentas
    if os.path.exists("cuentas.json"):
        with open("cuentas.json", "r") as f:
            data = json.load(f)
            for usuario, info in data.items():
                cuentas[usuario] = Cuenta_bancaria(usuario, info["contrasena"])
                cuentas[usuario].saldo = info["saldo"]

#Guardar cuentas
def guardar_cuentas():
    for usuario, cuenta in cuentas.items():
        data = {
            "usuario": {
                "nombre": cuenta.usuario,
                "contrasena": cuenta.contrasena,
                "saldo": cuenta.saldo
            }
        }

    with open("cuentas.json", "w") as f:
        json.dump(data, f, indent = 4)


#SignIn
def signIn():
    usuario = input("Ingrese su nombre de usuario: ")
    if usuario in cuentas.keys():
        print("El usuario ya tiene cuenta, por favor, inicie sesión")
        return
    contrasena = input("Ingrese su contraseña: ")
    cuentas[usuario] = Cuenta_bancaria(usuario, contrasena)
    guardar_cuentas()
    print(f"Usuario {usuario} registrado exitosamente")
#LogIn
def logIn():
    usuario = input("Ingrese su nombre de usuario: ")
    contrasena = input("Ingrese su contraseña: ")
    cuenta = cuentas.get(usuario)
    if cuenta and cuenta.contrasena == contrasena:
        print(f"Bienvenido {usuario}")
        menuUsuario(cuenta)
    else:
        print("Usuario o contraseña incorrectos")
#Menu
def menu():
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Iniciar Sesión")
        print("2. Registrarse")
        print("3. Salir")

        opc = input("Elija una opción: ")
        if opc == "1":
            logIn()
        elif opc == "2":
            signIn()
        elif opc == "3":
            print("Sesión Culminada")
            break
        else:
            print("Opción inválida")
#Menu dentro de la cuenta
def menuUsuario(cuenta):
    while True:
        print("\n--- MENÚ USUARIO ---")
        print("1. Mostrar Saldo")
        print("2. Depositar")
        print("3. Retirar")
        print("4. Transferir")
        print("5. Cerrar Sesión")

        opc = input("Elija una opción: ")
        if opc == "1":
            cuenta.mostrar_saldo()
        elif opc == "2":
            cuenta.deposito()
        elif opc == "3":
            cuenta.retirar()
        elif opc == "4":
            cuenta.transferir()
        elif opc == "5":
            break
        else:
            print("Opción inválida")
cargar_cuentas()
menu()