# Clase CuentaBancaria
class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    def mostrar_info(self):
        print("----------------------------")
        print(f"Titular: {self.titular}")
        print(f"Número de Cuenta: {self.numero_cuenta}")
        print(f"Saldo: {self.saldo:.2f}")
        print("----------------------------")

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print("Depósito realizado correctamente.")
        else:
            print("El monto debe ser mayor a 0.")

    def retirar(self, monto):
        if monto > self.saldo:
            print("Fondos insuficientes.")
        elif monto <= 0:
            print("El monto debe ser mayor a 0.")
        else:
            self.saldo -= monto
            print("Retiro realizado correctamente.")



cuentas = []

def crear_cuenta():
    titular = input("Ingrese nombre del titular: ")
    numero = input("Ingrese número de cuenta: ")

    for cuenta in cuentas:
        if cuenta.numero_cuenta == numero:
            print("Error: El número de cuenta ya existe.")
            return 

    try:
        saldo = float(input("Ingrese saldo inicial: "))
    except ValueError:
        print("Saldo inválido.")
        return

    nueva_cuenta = CuentaBancaria(titular, numero, saldo)
    cuentas.append(nueva_cuenta)
    print("Cuenta creada exitosamente.")

def mostrar_cuentas():
    if len(cuentas) == 0:
        print("No hay cuentas registradas.")
    else:
        for cuenta in cuentas:
            cuenta.mostrar_info()



def buscar_cuenta(numero):
    for cuenta in cuentas:
        if cuenta.numero_cuenta == numero:
            return cuenta
    return None



def realizar_deposito():
    numero = input("Ingrese número de cuenta: ")
    cuenta = buscar_cuenta(numero)

    if cuenta:
        try:
            monto = float(input("Ingrese monto a depositar: "))
            cuenta.depositar(monto)
        except ValueError:
            print("Monto inválido.")
    else:
        print("La cuenta no existe.")



def realizar_retiro():
    numero = input("Ingrese número de cuenta: ")
    cuenta = buscar_cuenta(numero)

    if cuenta:
        try:
            monto = float(input("Ingrese monto a retirar: "))
            cuenta.retirar(monto)
        except ValueError:
            print("Monto inválido.")
    else:
        print("La cuenta no existe.")



while True:
    print("\n===== MENÚ =====")
    print("1. Crear cuenta")
    print("2. Mostrar cuentas")
    print("3. Depositar dinero")
    print("4. Retirar dinero")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        crear_cuenta()
    elif opcion == "2":
        mostrar_cuentas()
    elif opcion == "3":
        realizar_deposito()
    elif opcion == "4":
        realizar_retiro()
    elif opcion == "5":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida. Intente nuevamente.")