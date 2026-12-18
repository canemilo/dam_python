import pytest
from clases import Tarjeta,TarjetaCredito


# ---------- __init__ ----------
@pytest.mark.parametrize("titular,saldo,excepcion,mensaje",[
(1,1000.0,TypeError,"El titular debe ser un string"),
("Dani","hola",TypeError,"El saldo debe ser un float"),
("Dani",-1.0,ValueError,"El saldo debe ser igual o superior a cero")




])
def test_constructor_tarjeta_error(titular,saldo,excepcion,mensaje):
    with pytest.raises(excepcion,match=mensaje):
        Tarjeta(titular,saldo)


def test_constructor_tarjeta_normal():
    cuenta = Tarjeta("Dani",1000.0)
    assert cuenta.saldo == 1000.0

def test_constructor_tarjeta_defecto():
    cuenta = Tarjeta("Dani")
    assert cuenta.saldo == 0.0

## test para pagar##

@pytest.mark.parametrize("saldo_inicial,cantidad,excepcion,mensaje", [
    (100.0, 0.0, ValueError, "La cantidad a pagar debe ser mayor que 0"),
    (500.0,1000.0,ValueError,"La cantidad a pagar es menor que saldo")
    
])
def test_pagar(saldo_inicial,cantidad,excepcion,mensaje):
    cuenta = Tarjeta("Dani", saldo_inicial)
    with pytest.raises(excepcion,match=mensaje):
        cuenta.pagar(cantidad)
    assert cuenta.saldo == saldo_inicial   


## test para recibir_ingresos##~

@pytest.mark.parametrize("saldo_inicial,cantidad,mensaje,excepcion",[
    (1000.0,0,ValueError,"El ingreso debe ser mayor que 0")



])
def test_recibir_ingresos(saldo_inicial,cantidad,excepcion,mensaje):
    cuenta = Tarjeta("Dani",saldo_inicial)
    with pytest.raises(excepcion,match=mensaje):
        cuenta.recibir_ingreso(cantidad)
    assert cuenta.saldo == saldo_inicial