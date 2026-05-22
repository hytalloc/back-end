import math

def somar(a: float, b: float) -> float:
    return a + b

def subtrair(a: float, b: float) -> float:
    return a - b

def multiplicar(a: float, b: float) -> float:
    return a * b

def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b

def potencia(base: float, exp: float) -> float:
    return base ** exp

"""Passo 4 - item1"""
def raiz_quadrada(numero: float) -> float:
    if numero < 0:
        raise ValueError("Não existe raiz real de número negativo.")
    return math.sqrt(numero)