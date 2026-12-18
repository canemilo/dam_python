import pytest
from clases import Tarjeta, TarjetaCredito


# =====================================================================
#                              TARJETA
# =====================================================================

## ---------------- Tarjeta: __init__ ---------------- ##
@pytest.mark.parametrize("titular,saldo,excepcion,mensaje", [
    (1, 100.0, TypeError, "El titular debe ser un string"),
    ("Dani", "hola", TypeError, "El saldo debe ser un float"),
    ("Dani", 100, TypeError, "El saldo debe ser un float"),
    ("Dani", -1.0, ValueError, "El saldo debe ser igual o superior a cero"),
])
def test_constructor_tarjeta_error(titular, saldo, excepcion, mensaje):
    with pytest.raises(excepcion, match=mensaje):
        Tarjeta(titular, saldo)


def test_constructor_tarjeta_normal():
    tarjeta = Tarjeta("Dani", 500.0)
    assert tarjeta.titular == "Dani"
    assert tarjeta.saldo == 500.0


def test_constructor_tarjeta_defecto():
    tarjeta = Tarjeta("Dani")
    assert tarjeta.saldo == 0.0


## ---------------- Tarjeta: pagar() ---------------- ##
@pytest.mark.parametrize("saldo,cantidad,excepcion,mensaje", [
    (100.0, 50, TypeError, "La cantidad debe ser un float"),
    (100.0, 0.0, ValueError, "La cantidad a pagar debe ser mayor que 0"),
    (100.0, -10.0, ValueError, "La cantidad a pagar debe ser mayor que 0"),
    (100.0, 100.01, ValueError, "Saldo insuficiente"),
    (0.0, 1.0, ValueError, "Saldo insuficiente"),
])
def test_pagar_error(saldo, cantidad, excepcion, mensaje):
    tarjeta = Tarjeta("Dani", saldo)
    with pytest.raises(excepcion, match=mensaje):
        tarjeta.pagar(cantidad)
    assert tarjeta.saldo == saldo   # si hay error, el saldo no cambia


@pytest.mark.parametrize("saldo,cantidad,saldo_final", [
    (100.0, 30.0, 70.0),
    (100.0, 0.5, 99.5),
    (100.0, 100.0, 0.0),     # límite: pagar todo el saldo
])
def test_pagar(saldo, cantidad, saldo_final):
    tarjeta = Tarjeta("Dani", saldo)
    tarjeta.pagar(cantidad)
    assert tarjeta.saldo == saldo_final


## ---------------- Tarjeta: recibir_ingreso() ---------------- ##
@pytest.mark.parametrize("cantidad,excepcion,mensaje", [
    (50, TypeError, "La cantidad debe ser un float"),
    ("hola", TypeError, "La cantidad debe ser un float"),
    (0.0, ValueError, "El ingreso debe ser mayor que 0"),
    (-10.0, ValueError, "El ingreso debe ser mayor que 0"),
])
def test_recibir_ingreso_error(cantidad, excepcion, mensaje):
    tarjeta = Tarjeta("Dani", 100.0)
    with pytest.raises(excepcion, match=mensaje):
        tarjeta.recibir_ingreso(cantidad)
    assert tarjeta.saldo == 100.0   # si hay error, el saldo no cambia


@pytest.mark.parametrize("saldo,cantidad,saldo_final", [
    (0.0, 50.0, 50.0),
    (100.0, 25.5, 125.5),
])
def test_recibir_ingreso(saldo, cantidad, saldo_final):
    tarjeta = Tarjeta("Dani", saldo)
    tarjeta.recibir_ingreso(cantidad)
    assert tarjeta.saldo == saldo_final


## ---------------- Tarjeta: __str__ ---------------- ##
def test_str_tarjeta():
    tarjeta = Tarjeta("Dani", 100.0)
    assert str(tarjeta) == "Titular: Dani | Saldo: 100.0"


# =====================================================================
#                          TARJETA CREDITO
# =====================================================================

## ---------------- TarjetaCredito: __init__ ---------------- ##
@pytest.mark.parametrize("titular,limite_credito,deuda_acumulada,saldo,excepcion,mensaje", [
    # titular
    (1, 1000.0, 0.0, 0.0, TypeError, "El titular debe ser un string"),
    # limite_credito
    ("Dani", "HOLA", 0.0, 0.0, TypeError, "El limite de credito debe ser un float"),
    ("Dani", -1.0, 0.0, 0.0, ValueError, "El limite de credito debe ser igual o superior a cero"),
    # deuda_acumulada
    ("Dani", 1000.0, "hola", 0.0, TypeError, "La deuda acumulada debe ser un float"),
    ("Dani", 1000.0, -10.0, 0.0, ValueError, "La deuda acumulada debe ser igual o superior a cero"),
    # saldo
    ("Dani", 1000.0, 0.0, "hola", TypeError, "El saldo debe ser un float"),
    ("Dani", 1000.0, 0.0, -1.0, ValueError, "El saldo debe ser igual o superior a cero"),
])
def test_constructor_tarjeta_credito_error(titular, limite_credito, deuda_acumulada, saldo, excepcion, mensaje):
    with pytest.raises(excepcion, match=mensaje):
        TarjetaCredito(titular, limite_credito, deuda_acumulada, saldo)


def test_constructor_tarjeta_credito_normal():
    tarjeta = TarjetaCredito("Dani", 1000.0, 200.0, 500.0)
    assert tarjeta.titular == "Dani"
    assert tarjeta.limite_credito == 1000.0
    assert tarjeta.deuda_acumulada == 200.0
    assert tarjeta.saldo == 500.0


def test_constructor_tarjeta_credito_defecto():
    tarjeta = TarjetaCredito("Dani", 1000.0)   # solo los obligatorios
    assert tarjeta.deuda_acumulada == 0.0
    assert tarjeta.saldo == 0.0


## ---------------- TarjetaCredito: posponer_pago() ---------------- ##
@pytest.mark.parametrize("deuda_acumulada,cantidad,excepcion,mensaje", [
    (0.0, 100, TypeError, "La cantidad debe ser un float"),
    (0.0, "hola", TypeError, "La cantidad debe ser un float"),
    (0.0, 0.0, ValueError, "La cantidad a posponer debe ser mayor que 0"),
    (0.0, -10.0, ValueError, "La cantidad a posponer debe ser mayor que 0"),
    (900.0, 100.01, ValueError, "Supero su limite de credito"),
    (0.0, 1500.0, ValueError, "Supero su limite de credito"),
])
def test_posponer_pago_error(deuda_acumulada, cantidad, excepcion, mensaje):
    tarjeta = TarjetaCredito("Dani", 1000.0, deuda_acumulada)
    with pytest.raises(excepcion, match=mensaje):
        tarjeta.posponer_pago(cantidad)
    assert tarjeta.deuda_acumulada == deuda_acumulada   # si hay error, la deuda no cambia


@pytest.mark.parametrize("deuda_acumulada,cantidad,deuda_final", [
    (0.0, 200.0, 200.0),
    (500.0, 250.0, 750.0),
    (900.0, 100.0, 1000.0),   # límite exacto: permitido
])
def test_posponer_pago(deuda_acumulada, cantidad, deuda_final):
    tarjeta = TarjetaCredito("Dani", 1000.0, deuda_acumulada)
    tarjeta.posponer_pago(cantidad)
    assert tarjeta.deuda_acumulada == deuda_final


## ---------------- TarjetaCredito: pagar_deudas() ---------------- ##
@pytest.mark.parametrize("saldo,deuda_acumulada", [
    (0.0, 100.0),
    (99.99, 100.0),   # límite: le falta muy poco
])
def test_pagar_deudas_error(saldo, deuda_acumulada):
    tarjeta = TarjetaCredito("Dani", 1000.0, deuda_acumulada, saldo)
    with pytest.raises(ValueError, match="No es posible pagar las deudas, saldo insuficiente"):
        tarjeta.pagar_deudas()
    assert tarjeta.saldo == saldo                       # no cambia nada
    assert tarjeta.deuda_acumulada == deuda_acumulada


@pytest.mark.parametrize("saldo,deuda_acumulada,saldo_final", [
    (500.0, 200.0, 300.0),
    (100.0, 100.0, 0.0),     # límite: saldo justo igual a la deuda
    (500.0, 0.0, 500.0),     # sin deuda: no cambia nada
])
def test_pagar_deudas(saldo, deuda_acumulada, saldo_final):
    tarjeta = TarjetaCredito("Dani", 1000.0, deuda_acumulada, saldo)
    tarjeta.pagar_deudas()
    assert tarjeta.saldo == saldo_final
    assert tarjeta.deuda_acumulada == 0.0


## ---------------- TarjetaCredito: métodos heredados ---------------- ##
def test_tarjeta_credito_hereda_pagar():
    tarjeta = TarjetaCredito("Dani", 1000.0, saldo=100.0)
    tarjeta.pagar(40.0)
    assert tarjeta.saldo == 60.0


def test_tarjeta_credito_hereda_recibir_ingreso():
    tarjeta = TarjetaCredito("Dani", 1000.0)
    tarjeta.recibir_ingreso(50.0)
    assert tarjeta.saldo == 50.0


## ---------------- TarjetaCredito: __str__ ---------------- ##
def test_str_tarjeta_credito():
    tarjeta = TarjetaCredito("Dani", 1000.0, 200.0, 500.0)
    assert str(tarjeta) == ("Titular: Dani | Saldo: 500.0 | Deuda Acumulada: 200.0"
                            " | Límite Crédito: 1000.0")