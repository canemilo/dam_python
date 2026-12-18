from tarjeta import Tarjeta,TarjetaCredito
import pytest 



@pytest.mark.parametrize("titular,saldo,excepcion,mensaje",[
    
    (1,100.0,TypeError,"El titular debe ser un string"),
    ("Dani",100,TypeError,"El saldo debe ser un float"),
    ("Dani",-0.01,ValueError,"El saldo debe ser igual o superior a cero")
    
])
def test_constructor_tarjeta_error(titular,saldo,excepcion,mensaje):
    with pytest.raises(excepcion,match=mensaje):
        Tarjeta(titular,saldo)
        
        
def test_constructor_tarjeta_normal():
    tarjeta = Tarjeta("Dani",10.0)
    assert tarjeta.titular == "Dani"
    assert tarjeta.saldo == 10.0

def test_constructor_tarjeta_limite():
    tarjeta = Tarjeta("Dani", 0.0)
    assert tarjeta.saldo == 0.0
    


@pytest.mark.parametrize("saldo,cantidad,excepcion,mensaje", [
    (100.0, 10, TypeError, "Cantidad debe ser un float"),
    (100.0, 0.0, ValueError, "Cantidad debe ser superior a 0"),
    (100.0, -0.01, ValueError, "Cantidad debe ser superior a 0"),
    (100.0, 100.01, ValueError, "No tienes saldo suficiente"),
])
def test_pagar_error(saldo, cantidad, excepcion, mensaje):
    tarjeta = Tarjeta("Dani", saldo)                 # 1. Preparo
    with pytest.raises(excepcion, match=mensaje):
        tarjeta.pagar(cantidad)                      # 2. Hago (debe fallar)
    assert tarjeta.saldo == saldo                    # 3. Compruebo: el saldo no ha cambiado
