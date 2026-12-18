from abc import ABC, abstractmethod


class PagoElectronico(ABC):
    @abstractmethod
    def pagar(self, cantidad: float):
        pass

    @abstractmethod
    def recibir_ingreso(self, cantidad: float):
        pass


class Tarjeta():
    def __init__(self, titular: str, saldo: float = 0.0):
        if not isinstance(titular,str):
            raise TypeError("El titular debe ser un string")
        if not isinstance(saldo,float):
            raise TypeError("El saldo debe ser un float")
        if saldo < 0:
            raise ValueError("El saldo debe ser igual o superior a cero")
       
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad: float):
        if not isinstance(cantidad,float):
            raise TypeError("La cantidad debe ser un float")
        if cantidad <= 0:
            raise ValueError("La cantidad a pagar debe ser mayor que 0")
        if self.saldo - cantidad < 0:
            raise ValueError(f"Saldo insuficiente: {self.saldo}")
        self.saldo -= cantidad
        
    def recibir_ingreso(self, cantidad: float):
        if not isinstance(cantidad,float):
            raise TypeError("La cantidad debe ser un float")
        if cantidad <= 0:
            raise ValueError("El ingreso debe ser mayor que 0")
        
        self.saldo += cantidad

    def __str__(self):
        return f"Titular: {self.titular} | Saldo: {self.saldo}"


class TarjetaCredito(Tarjeta):
    def __init__(self, titular: str, limite_credito: float,
                 deuda_acumulada: float = 0.0, saldo: float = 0.0):
        super().__init__(titular, saldo)   # valida titular y saldo
        if not isinstance(limite_credito, float):
            raise TypeError("El limite de credito debe ser un float")
        if limite_credito < 0:
            raise ValueError("El limite de credito debe ser igual o superior a cero")
        if not isinstance(deuda_acumulada, float):
            raise TypeError("La deuda acumulada debe ser un float")
        if deuda_acumulada < 0:
            raise ValueError("La deuda acumulada debe ser igual o superior a cero")

        self.limite_credito = limite_credito
        self.deuda_acumulada = deuda_acumulada

    def posponer_pago(self, cantidad: float):
                
        if not isinstance(cantidad,float):
            raise TypeError("La cantidad debe ser un float")
        if cantidad <= 0:
            raise ValueError("La cantidad a posponer debe ser mayor que 0")
        if self.deuda_acumulada + cantidad > self.limite_credito:
            raise ValueError("Supero su limite de credito")
        
        self.deuda_acumulada += cantidad
        

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise ValueError(f"No es posible pagar las deudas, saldo insuficiente | Saldo: {self.saldo} | Deuda: {self.deuda_acumulada}")
        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0.0
    

    def __str__(self):
        return f"{super().__str__()} | Deuda Acumulada: {self.deuda_acumulada} | Límite Crédito: {self.limite_credito}"
