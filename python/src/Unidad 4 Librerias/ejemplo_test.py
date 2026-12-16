import pytest
from libreria import *
# importamos todo de la libreria.py para poder testear las funciones

####### CASOS QUE DEBEMOS COMPROBAR: ##########
#  - Caso "feliz" = cuando la funcion se comporta como esperamos
#
#  - Casp "limite" = cuando la funcion se comporta como esperamos pero con valores limite al borde de fallar  
#
#  - Errores = que se lanzan los errores adecuados ( raise ValueError ) valores negatios, valores no numericos, etc
##########################################################################################################

################################################################
############## SUMATORIO #######################################
###############################################################
def test_sumatorio_0():
    entrada = 0
    resultado_esperado = 0
    resultado_obtenido = sumatorio(0)
    assert resultado_obtenido == resultado_esperado


def test_sumatorio_1():
    # assert es una función que nos permite comprobar si el resultado de la función es el esperado
    # 1. Preparacion
    entrada = 3
    resultado_esperado = 6
    # 2. Accion
    resultado_obtenido = sumatorio(entrada)
    # 3. Validacion
    ## assert -> compara el resultado obtenido con el resultado esperado
    assert resultado_obtenido == resultado_esperado

def test_sumatorio_error_menor_que_cero():
    with pytest.raises(ValueError):
        sumatorio(-1)



################################################################
############## FACTORIAL #######################################
###############################################################

def test_factorial_0():
    entrada = 0
    resultado_esperado = 1
    resultado_obtenido = factorial(entrada)
    assert resultado_obtenido == resultado_esperado
print("----------------------------------------------------------------------------------------------------------------------------------------------------------------")
def test_factorial_1():
    entrada = 5
    resultado_esperado = 120
    resultado_obtenido = factorial(entrada)
    assert resultado_obtenido == resultado_esperado
print("----------------------------------------------------------------------------------------------------------------------------------------------------------------")
def test_factorial_2():
    entrada = 2
    resultado_esperado = 2
    resultado_obtenido = factorial(entrada)
    assert resultado_obtenido == resultado_esperado
print("----------------------------------------------------------------------------------------------------------------------------------------------------------------")
def test_factoria_error_menor_que_cero():
    with pytest.raises(ValueError):
        factorial(-1)
print("----------------------------------------------------------------------------------------------------------------------------------------------------------------")
def test_factoria_error_tipo():
    with pytest.raises(TypeError):
        factorial("hola")
print("----------------------------------------------------------------------------------------------------------------------------------------------------------------")





