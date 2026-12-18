class Tarjeta:
    def __init__(self, titular: str, saldo: float = 0.0):
        if not isinstance(titular, str):
            raise TypeError("El titular debe ser un string")
        if not isinstance(saldo, float):
            raise TypeError("El saldo debe ser un float")
        if saldo < 0.0:
            raise ValueError("El saldo debe ser igual o superior a cero")

        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad: float):
        if not isinstance(cantidad, float):
            raise TypeError("Cantidad debe ser un float")
        if cantidad <= 0:
            raise ValueError("Cantidad debe ser superior a 0")
        if self.saldo < cantidad:
            raise ValueError(f"No tienes saldo suficiente : {self.saldo}")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad: float):
        if not isinstance(cantidad, float):
            raise TypeError("Cantidad debe ser un float")
        if cantidad <= 0:
            raise ValueError("Cantidad debe ser superior a 0")
        self.saldo += cantidad

    def __eq__(self, otra):
        if not isinstance(otra, Tarjeta):
            return NotImplemented
        return self.titular == otra.titular and self.saldo == otra.saldo

    def __gt__(self, otra):
        if not isinstance(otra, Tarjeta):
            return NotImplemented
        return self.saldo > otra.saldo

class TarjetaCredito(Tarjeta):
    def __init__(self, titular: str, limite_credito: int,
                 saldo: float = 0.0, deuda_acumulada: int = 0):
        super().__init__(titular, saldo)   # Tarjeta ya valida titular y saldo

        if isinstance(limite_credito, bool) or not isinstance(limite_credito, int):
            raise TypeError("Limite credito debe ser un int")
        if limite_credito < 0:
            raise ValueError("Limite credito debe ser igual o superior a cero")
        if isinstance(deuda_acumulada, bool) or not isinstance(deuda_acumulada, int):
            raise TypeError("Deuda acumulada debe ser un int")
        if deuda_acumulada < 0:
            raise ValueError("Deuda acumulada debe ser igual o superior a cero")

        self.limite_credito = limite_credito
        self.deuda_acumulada = deuda_acumulada

    def posponer_pago(self, cantidad: float):
        if not isinstance(cantidad, float):
            raise TypeError("Cantidad debe ser un float")
        if cantidad <= 0:
            raise ValueError("Cantidad debe ser superior a 0")
        if self.deuda_acumulada + cantidad > self.limite_credito:
            raise ValueError("La deuda superaría el límite de crédito")
        self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise ValueError("No tienes saldo suficiente para pagar las deudas")
        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0
    
    # Redefine desde el padre con super()
    def __eq__(self, otra):
        if not isinstance(otra, TarjetaCredito):
            return NotImplemented
        return (super().__eq__(otra)                          # titular y saldo (de Tarjeta)
                and self.deuda_acumulada == otra.deuda_acumulada
                and self.limite_credito == otra.limite_credito)