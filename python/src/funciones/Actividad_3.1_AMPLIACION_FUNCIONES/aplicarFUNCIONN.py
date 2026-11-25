
def sumatorio(n):
    if n < 0:
        raise ValueError(f"Numero negativo no permitido:'{n}'")

    total = 0

    for i in range(1,n+1):
        total += i

    return total

def factorial(n):
    if n < 1:
        raise ValueError(f"Numero no permitido : '{n}'")

    total = 1

    for i in range(1,n+1):
        total *= i

    return total


def aplicar_funcion(numero,operacion):

    operacion = operacion.lower()

    if operacion == "sumatorio":
        return sumatorio(numero)
    elif operacion == "factorial":
        return factorial(numero)
    else:
        raise ValueError(f"Error en la operacion , no permitida! --> '{operacion}'")

try:
    print(aplicar_funcion(10,"sum"))
except ValueError as e:
    print("ERROR CAPTURADO -> ", e)