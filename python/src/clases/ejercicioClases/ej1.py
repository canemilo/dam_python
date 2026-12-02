class CuentaBancaria:
    
    def __init__(self,titular="sin nombre",saldo=0):
        if saldo < 0:
           raise ValueError(f"EL saldo no puede ser menor a 0")
       
        self.titular=titular
        self.saldo=saldo




    def depositar(self,cantidad):
        if cantidad > 0:
            self.saldo += cantidad
        else:
            raise ValueError("La cantidad a depositar debe ser mayor a 0")
            
    def retirar(self,cantidad):
        if cantidad > 0 and self.saldo >= cantidad:
            self.saldo -= cantidad
        else:
            raise ValueError("fondos insifucientes")
        
    
    
    def __str__(self):
        return f"Cuenta de '{self.titular}' | Saldo: '{self.saldo}'"
    
    
    def __eq__(self,otro):
        if not isinstance (otro,CuentaBancaria):
            return False
        else:
            return self.titular == otro.titular and self.saldo == otro.saldo
        
    
    
    
            