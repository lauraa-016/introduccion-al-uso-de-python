class Tarjeta:
    def __init__(self, titular, saldo = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad):
        if cantidad > self.saldo:
            raise ValueError("Error")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad):
        self.saldo += cantidad

class TarjetaCredito(Tarjeta):
    def __init__(self, titular, limite_credito, saldo = 0, deuda_acumulada = 0):
        super().__init__(titular, saldo)
        self.limite_credito = limite_credito
        self.deuda_acumulada = deuda_acumulada

    def posponer_pago(self, cantidad):
        if cantidad + self.deuda_acumulada > self.limite_credito:
            raise ValueError("Error")
        self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise ValueError("Error")
        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0

# PRUEBAS 
tarjeta = Tarjeta("Laura")

tarjeta.recibir_ingreso(100)
tarjeta.pagar(30)

print(tarjeta.saldo)  # 70


tarjeta_credito = TarjetaCredito("Laura", 500)

tarjeta_credito.recibir_ingreso(200)
tarjeta_credito.posponer_pago(150)

print(tarjeta_credito.saldo)           # 200
print(tarjeta_credito.deuda_acumulada) # 150

tarjeta_credito.pagar_deudas()

print(tarjeta_credito.saldo)           # 50
print(tarjeta_credito.deuda_acumulada) # 0