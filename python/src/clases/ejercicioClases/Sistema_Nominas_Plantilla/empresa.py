from abc import ABC, abstractmethod

class Pagable(ABC):
    @abstractmethod
    def calcular_nomina(self) -> float:
        pass


class Empleado(Pagable):
    def __init__(self, dni: str, nombre: str, salario_base: float):
        if len(dni) == 0:
            raise ValueError("El DNI no puede estar vacío")
        if len(nombre) == 0:
            raise ValueError("El nombre no puede estar vacío")
        if salario_base < 1000:
            raise ValueError("El salario base debe ser al menos 1000 €")
            
        self.dni = dni
        self.nombre = nombre
        self.salario_base = salario_base
    
    def calcular_nomina(self) -> float:
        return self.salario_base
    
    def __str__(self):
        return f"[{self.dni}] {self.nombre} - Base: {self.salario_base} €"
    
    def __eq__(self, otro):
        if not isinstance(otro, Empleado):
            return False
        else:
            return True


class Desarrollador(Empleado):
    def __init__(self, dni: str, nombre: str, salario_base: float, lenguaje_principal: str, horas_extra: int = 0):
        super().__init__(dni, nombre, salario_base)
        if horas_extra < 0:
            raise ValueError("Las horas extra no pueden ser negativas")
        
        self.lenguaje_principal = lenguaje_principal
        self.horas_extra = horas_extra
    
    def registrar_horas_extra(self, horas: int):
        if horas <= 0:
            raise ValueError("Las horas a registrar deben ser mayores a 0")
        self.horas_extra += horas
        
    def calcular_nomina(self) -> float:
        nomina = super().calcular_nomina() + (self.horas_extra * 25.0)
        if self.lenguaje_principal in ["Python", "Java"]:
            nomina += 150.0
        return nomina

    def __str__(self):
        return f"{super().__str__()} | Lenguaje : '{self.lenguaje_principal}' | Horas Extras : '{self.horas_extra}'. "
    
    
class Comercial(Empleado):
    def __init__(self, dni: str, nombre: str, salario_base: float, ventas_mes: float = 0.0):
        super().__init__(dni, nombre, salario_base)
        if ventas_mes < 0:
            raise ValueError("Las ventas del mes no pueden ser negativas")
        
        self.ventas_mes = ventas_mes
        
    def anadir_venta(self, importe: float):
        if importe <= 0:
            raise ValueError("El importe debe ser mayor a 0")
        self.ventas_mes += importe
        
    def calcular_nomina(self) -> float:
        return super().calcular_nomina() + (self.ventas_mes * 0.10)



class Departamento:
    def __init__(self, nombre_dpt: str):
        if len(nombre_dpt) == 0:
            raise ValueError("El nombre del departamento no puede estar vacío")
        
        self.nombre_dpt = nombre_dpt
        self.empleados = []
        
    def __str__(self):
        return f"Departamento : '{self.nombre_dpt}' | ('{len(self.empleados)}' empleados)"
        
    def contratar(self, empleado: Empleado):
        if empleado in self.empleados:
            raise ValueError(f"El empleado '{empleado}' ya existe")
        else:
            print(f"El empleado '{empleado}' ha sido añadido a la lista")
            self.empleados.append(empleado)
            
    def calcular_gasto_total_nominas(self) -> float:
        total = 0.0
        for emp in self.empleados:
            total += emp.calcular_nomina()
        return total
    
    def mostrar_plantilla(self):
        print(f"--- PLANTILLA DE {self.nombre_dpt.upper()} ---")
        for emp in self.empleados:
            print(f"{emp} | Nómina final: {emp.calcular_nomina()} €")
