from tarjeta import Tarjeta, TarjetaCredito
import pytest

####### CASOS QUE DEBEMOS COMPROBAR: ##########
#  - Caso "feliz"  = la clase se comporta como esperamos
#  - Caso "limite" = se comporta bien con valores al borde de fallar
#  - Errores       = se lanzan los errores adecuados
###############################################


## ================================================================ ##
## ======================== TEST TARJETA ========================== ##
## ================================================================ ##

## ---------- CONSTRUCTOR TARJETA ------------- ##
@pytest.mark.parametrize("titular,saldo,excepcion,mensaje", [
    (1, 100.0, TypeError, "El titular debe ser un string"),
    ("Dani", 100, TypeError, "El saldo debe ser un float"),
    ("Dani", -0.01, ValueError, "El saldo debe ser igual o superior a cero"),
])
def test_constructor_tarjeta_error(titular, saldo, excepcion, mensaje):
    with pytest.raises(excepcion, match=mensaje):
        Tarjeta(titular, saldo)


def test_constructor_tarjeta_normal():
    tarjeta = Tarjeta("Dani", 10.0)
    assert tarjeta.titular == "Dani"
    assert tarjeta.saldo == 10.0


def test_constructor_tarjeta_limite():
    tarjeta = Tarjeta("Dani", 0.0)
    assert tarjeta.saldo == 0.0


def test_constructor_tarjeta_defecto():
    tarjeta = Tarjeta("Dani")              # sin saldo -> por defecto
    assert tarjeta.saldo == 0.0


## ---------- PAGAR() ------------- ##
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
    assert tarjeta.saldo == saldo                    # 3. El saldo no ha cambiado


@pytest.mark.parametrize("saldo,cantidad,saldo_final", [
    (100.0, 30.0, 70.0),       # feliz
    (100.0, 0.01, 99.99),      # límite: el pago más pequeño
    (100.0, 100.0, 0.0),       # límite: pagar todo el saldo
])
def test_pagar_normal(saldo, cantidad, saldo_final):
    tarjeta = Tarjeta("Dani", saldo)                 # 1. Preparo
    tarjeta.pagar(cantidad)                          # 2. Hago
    assert tarjeta.saldo == saldo_final              # 3. Compruebo


## ---------- RECIBIR_INGRESO() ------------- ##
@pytest.mark.parametrize("cantidad,excepcion,mensaje", [
    (10, TypeError, "Cantidad debe ser un float"),
    (0.0, ValueError, "Cantidad debe ser superior a 0"),
    (-0.01, ValueError, "Cantidad debe ser superior a 0"),
])
def test_recibir_ingreso_error(cantidad, excepcion, mensaje):
    tarjeta = Tarjeta("Dani", 100.0)                 # 1. Preparo
    with pytest.raises(excepcion, match=mensaje):
        tarjeta.recibir_ingreso(cantidad)            # 2. Hago (debe fallar)
    assert tarjeta.saldo == 100.0                    # 3. El saldo no ha cambiado


@pytest.mark.parametrize("saldo,cantidad,saldo_final", [
    (100.0, 20.0, 120.0),      # feliz
    (100.0, 0.01, 100.01),     # límite: el ingreso más pequeño
    (100.0, 100.0, 200.0),     # feliz: ingreso grande
])
def test_recibir_ingreso_normal(saldo, cantidad, saldo_final):
    tarjeta = Tarjeta("Dani", saldo)                 # 1. Preparo
    tarjeta.recibir_ingreso(cantidad)                # 2. Hago
    assert tarjeta.saldo == saldo_final              # 3. Compruebo


## ================================================================ ##
## ===================== TEST TARJETA CREDITO ===================== ##
## ================================================================ ##

## ---------- CONSTRUCTOR TARJETA CREDITO ------------- ##
@pytest.mark.parametrize("titular,limite_credito,saldo,deuda_acumulada,excepcion,mensaje", [
    # titular (lo valida Tarjeta)
    (1, 1000, 100.0, 0, TypeError, "El titular debe ser un string"),
    # saldo (lo valida Tarjeta)
    ("Dani", 1000, 100, 0, TypeError, "El saldo debe ser un float"),
    ("Dani", 1000, -0.01, 0, ValueError, "El saldo debe ser igual o superior a cero"),
    # limite_credito
    ("Dani", "abc", 100.0, 0, TypeError, "Limite credito debe ser un int"),
    ("Dani", 1000.0, 100.0, 0, TypeError, "Limite credito debe ser un int"),
    ("Dani", True, 100.0, 0, TypeError, "Limite credito debe ser un int"),
    ("Dani", -1, 100.0, 0, ValueError, "Limite credito debe ser igual o superior a cero"),
    # deuda_acumulada
    ("Dani", 1000, 100.0, "abc", TypeError, "Deuda acumulada debe ser un int"),
    ("Dani", 1000, 100.0, False, TypeError, "Deuda acumulada debe ser un int"),
    ("Dani", 1000, 100.0, -1, ValueError, "Deuda acumulada debe ser igual o superior a cero"),
])
def test_constructor_tarjeta_credito_error(titular, limite_credito, saldo, deuda_acumulada, excepcion, mensaje):
    with pytest.raises(excepcion, match=mensaje):
        TarjetaCredito(titular, limite_credito, saldo, deuda_acumulada)


def test_constructor_tarjeta_credito_normal():
    tarjeta = TarjetaCredito("Dani", 1000, 2000.0, 200)
    assert tarjeta.titular == "Dani"
    assert tarjeta.limite_credito == 1000
    assert tarjeta.saldo == 2000.0
    assert tarjeta.deuda_acumulada == 200


def test_constructor_tarjeta_credito_limite():
    tarjeta = TarjetaCredito("Dani", 0, 0.0, 0)
    assert tarjeta.titular == "Dani"
    assert tarjeta.limite_credito == 0
    assert tarjeta.saldo == 0.0
    assert tarjeta.deuda_acumulada == 0


def test_constructor_tarjeta_credito_defecto():
    tarjeta = TarjetaCredito("Dani", 1000)           # solo los obligatorios
    assert tarjeta.titular == "Dani"
    assert tarjeta.limite_credito == 1000
    assert tarjeta.saldo == 0.0
    assert tarjeta.deuda_acumulada == 0


## ---------- POSPONER_PAGO() ------------- ##
@pytest.mark.parametrize("deuda_acumulada,cantidad,excepcion,mensaje", [
    (0, 100, TypeError, "Cantidad debe ser un float"),
    (0, "abc", TypeError, "Cantidad debe ser un float"),
    (0, 0.0, ValueError, "Cantidad debe ser superior a 0"),
    (0, -0.01, ValueError, "Cantidad debe ser superior a 0"),
    (900, 100.01, ValueError, "La deuda superaría el límite de crédito"),   # se pasa por poco
    (0, 1000.01, ValueError, "La deuda superaría el límite de crédito"),
])
def test_posponer_pago_error(deuda_acumulada, cantidad, excepcion, mensaje):
    tarjeta = TarjetaCredito("Dani", 1000, 0.0, deuda_acumulada)   # 1. Preparo (límite 1000)
    with pytest.raises(excepcion, match=mensaje):
        tarjeta.posponer_pago(cantidad)                            # 2. Hago (debe fallar)
    assert tarjeta.deuda_acumulada == deuda_acumulada              # 3. La deuda no ha cambiado


@pytest.mark.parametrize("deuda_acumulada,cantidad,deuda_final", [
    (0, 200.0, 200.0),         # feliz
    (500, 250.0, 750.0),       # feliz: ya tenía deuda
    (900, 100.0, 1000.0),      # límite: justo el límite de crédito
])
def test_posponer_pago_normal(deuda_acumulada, cantidad, deuda_final):
    tarjeta = TarjetaCredito("Dani", 1000, 0.0, deuda_acumulada)   # 1. Preparo (límite 1000)
    tarjeta.posponer_pago(cantidad)                                # 2. Hago
    assert tarjeta.deuda_acumulada == deuda_final                  # 3. Compruebo


## ---------- PAGAR_DEUDAS() ------------- ##
@pytest.mark.parametrize("saldo,deuda_acumulada", [
    (0.0, 100),
    (99.99, 100),              # le falta muy poco
])
def test_pagar_deudas_error(saldo, deuda_acumulada):
    tarjeta = TarjetaCredito("Dani", 1000, saldo, deuda_acumulada)  # 1. Preparo
    with pytest.raises(ValueError, match="No tienes saldo suficiente para pagar las deudas"):
        tarjeta.pagar_deudas()                                      # 2. Hago (debe fallar)
    assert tarjeta.saldo == saldo                                   # 3. No cambia nada
    assert tarjeta.deuda_acumulada == deuda_acumulada


@pytest.mark.parametrize("saldo,deuda_acumulada,saldo_final", [
    (500.0, 200, 300.0),       # feliz
    (100.0, 100, 0.0),         # límite: saldo justo igual a la deuda
    (500.0, 0, 500.0),         # sin deuda: no cambia nada
])
def test_pagar_deudas_normal(saldo, deuda_acumulada, saldo_final):
    tarjeta = TarjetaCredito("Dani", 1000, saldo, deuda_acumulada)  # 1. Preparo
    tarjeta.pagar_deudas()                                          # 2. Hago
    assert tarjeta.saldo == saldo_final                             # 3. Compruebo
    assert tarjeta.deuda_acumulada == 0