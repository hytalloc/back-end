import pytest
from src.calculadora.operacoes import(raiz_quadrada, somar, subtrair, multiplicar, dividir, potencia)

def test_somar_positivos():
    assert somar(2, 3) == 5

def test_somar_negativos():
    assert somar(-1,-4) == -5

"""Passo 2 - item 1"""
def test_subtrair_positivos():
    assert subtrair(10, 4) == 6

"""Passo 2 - item 2"""
def test_subtrair_negativos():
    assert subtrair(-5, -3) == -2

def test_multiplicar():
    assert multiplicar(4, 5) == 20

def test_dividir():
    assert dividir(10, 2) == 5

"""Passo 2 - item 3"""
def test_potencia_quadrado():
    assert potencia(3, 2) == 9

"""Passo 2 - item 4"""
def test_potencia_expoente_zero():
    assert potencia(5, 0) == 1

"""Passo 3 - item 1"""
def test_potencia_expoente_negativo():
    assert potencia (2, -3) == pytest.approx(0.125)

"""Passo 4 - item 2"""
def test_raiz_quadrada_valida():
    assert raiz_quadrada(16) == 4

"""Passo 4 - item 2"""
def test_raiz_quadrada_numero_negativo_levanta_excecao():
    with pytest.raises(ValueError, match="Não existe raiz real de número negativo."):
        raiz_quadrada(-9)