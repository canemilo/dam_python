from abc import ABC,abstractmethod




class Empleado(ABC):
    def __init__(self,id_empleado:int,nombre:str,salario_base:float = 0):
        self.id_empleado=id_empleado
        self.nombre=nombre
        self.salario_base=salario_base



    @abstractmethod
    def calcular_salario(self)->float:
        pass

    @abstractmethod
    def obtener_rol(self)->str:
        pass

    def __str__(self):
        return f"[{self.id_empleado}] | {self.nombre} | Salario: {self.salario_base}"


    def __gt__(self, otro):
        if self.calcular_salario() > otro.calcular_salario():
            return True
        else:
            return False


class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, id_empleado, nombre, salario_base = 0,bono_fijo : float=100):
        super().__init__(id_empleado, nombre, salario_base)
        self.bono_fijo = bono_fijo




    def calcular_salario(self)->float:
      return self.salario_base + self.bono_fijo


    def obtener_rol(self)->str:
        return "Tiempo Completo"

    def __str__(self):
        return f"{super().__str__()} | Bono Fijo : {self.bono_fijo} | Rol: {self.obtener_rol()}"

class EmpleadoTiempoParcial(Empleado):
    def __init__(self, id_empleado, nombre,horas:int,salario_hora:float):
        super().__init__(id_empleado, nombre)
        self.horas = horas
        self.salario_hora=salario_hora




    def calcular_salario(self)->float:
        return self.horas * self.salario_hora


    def obtener_rol(self)->str:
        return "Tiempo Parcial"
    
    def __str__(self):
        return f"{super().__str__()} |  Horas: {self.horas} | Salario Hora: {self.salario_hora} | Rol : {self.obtener_rol()}"



class Gerente(Empleado):
    def __init__(self, id_empleado, nombre, salario_base = 0,empleados_a_cargo:int=0,comision_por_empleado:float=0):
        super().__init__(id_empleado, nombre, salario_base)
        self.empleados_a_cargo=empleados_a_cargo
        self.comision_por_empleado=comision_por_empleado




    def calcular_salario(self)->float:
        return self.salario_base + ( self.empleados_a_cargo * self.comision_por_empleado )

    

    def obtener_rol(self):
        return "Gerente"

    def __str__(self):
        return f"{super().__str__()} Empleados a cargo: {self.empleados_a_cargo} | Comision por empleado: {self.comision_por_empleado} | Rol : {self.obtener_rol()}"



emp1 = EmpleadoTiempoCompleto(1,"Pikachu",1000,200.0)
print(emp1)

emp2 = EmpleadoTiempoParcial(2,"Charizard",40,7.5)
print(emp2)

ger1 = Gerente(3,"Bulbasaur",1500,10,50)
print(ger1)

print("SALARIOS")
print(f"Empleado a tiempo completo : {emp1.calcular_salario()} €")
print(f"Empleado a tiempo parcial : {emp2.calcular_salario()} €")
print(f"Gerente : {ger1.calcular_salario()} €")