from abc import ABC,abstractmethod

class Facturable(ABC):
    @abstractmethod
    def calcular_importe_final(self)->float:
        pass
    
    @abstractmethod
    def generar_resumen(self)->str:
        pass
    

class Consulta(Facturable):
    def __init__(self,codigo:str,paciente:str,precio_base:float):
        
        if len(codigo) == 0:
            raise ValueError("Codigo incorrecto")
        if len(paciente) == 0:
            raise ValueError("Paciente incorrecto")
        if precio_base <= 0:
            raise ValueError("Precio base no permitido menor a 0")
    
        self.codigo=codigo
        self.paciente=paciente
        self.precio_base=precio_base
        
    def calcular_importe_final(self)->float:
        return self.precio_base
    
    def generar_resumen(self):
        return f"Consulta : '{self.codigo}' | Paciente : '{self.paciente}' "
    
    def __str__(self):
        return f"'{self.generar_resumen()}' | Base: '{self.precio_base}'"
    
    def __eq__(self, otro):
        if not isinstance(otro,Consulta):
            return False
        else:
            return self.codigo == otro.codigo
        

class ConsultaGeneral(Consulta):
    
    def __init__(self, codigo, paciente, precio_base,con_seguro:bool=False):
        super().__init__(codigo, paciente, precio_base)
        self.con_seguro = con_seguro
        
    def calcular_importe_final(self):
        if self.con_seguro == True:
            return super().calcular_importe_final() * 0.20
        else:
            return super().calcular_importe_final()
        
    def __str__(self):
        return f"{super().__str__()} | Seguro: {self.con_seguro}"
    
class ConsultaEspecialista(Consulta):
    
    def __init__(self, codigo, paciente, precio_base,especialidad:str,pruebas_realizadas:int = 0):
        super().__init__(codigo, paciente, precio_base)
        if len(especialidad) == 0:
            raise ValueError("Especialidad no puede estar en blanco")
        if pruebas_realizadas < 0:
            raise ValueError("Pruebas no puede ser negativo")
        
        self.especialidad=especialidad
        self.prueba_realizadas=pruebas_realizadas
        
    def calcular_importe_final(self):
        return super().calcular_importe_final() + (self.prueba_realizadas * 45)
    
    def anadir_prueba(self, cantidad: int = 1):
        if cantidad <= 0:
            raise ValueError("Cantidad no puede ser negativo")
        self.prueba_realizadas += cantidad
        
    def __str__(self):
        return f"'{super().__str__()}'| Especialidad : '{self.especialidad}' | Pruebas Realizadas: '{self.prueba_realizadas}'"
    
    
class AgendaClinica():
    def __init__(self,nombre_clinica:str):
        if len(nombre_clinica) == 0:
            raise ValueError("Nombre de clinica vacio no permitido")
        self.nombre_clinica=nombre_clinica
        self.consultas=[]
        
    def registrar_consulta(self,consulta:Consulta):
        if consulta in self.consultas:
            raise ValueError("Ya existe consulta")
        else:
            print("Consulta añadida")
            self.consultas.append(consulta)
        
    def cancelar_consulta(self, codigo: str):
        for c in self.consultas:
            if c.codigo == codigo:
                self.consultas.remove(c)
                print(f"Consulta {codigo} cancelada.")
                return
        raise ValueError(f"No existe ninguna consulta con código {codigo}")

    


