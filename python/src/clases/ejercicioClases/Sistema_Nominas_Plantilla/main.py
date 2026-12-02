from empresa import Departamento,Desarrollador,Comercial

dpto = Departamento("Ingenieria y Ventas")

dev1 = Desarrollador("11111111A","Canela",1800,"Python")
dev2 = Desarrollador("11111111B","Milo",1300,"PhP")
com1 = Comercial("33333333C","Kiki",1900)

print(dpto)

print(dev1)
print(dev2)
print(com1)


print("CONTRATACION")

print(dpto.contratar(dev1))
print(dpto.contratar(dev2))
dpto.contratar(com1)

print()

print("Probar el bloqueo de DNI duplicado")
dev_repe = Desarrollador("11111111A","Canela",1800,"Python")

try:
    dpto.contratar(dev_repe)
except ValueError as e:
    print(f"Bloqueo correcto: {e}")


print()
print("Registrar horas extra y ventas, y mostrar resultados:")

dev1.registrar_horas_extra(10)
com1.anadir_venta(2777.99)

dpto.mostrar_plantilla()
print(f"Gasto total en nóminas: '{dpto.calcular_gasto_total_nominas()}' €")