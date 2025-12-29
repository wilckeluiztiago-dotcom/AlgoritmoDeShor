"""
Módulo de Utilitários para o Algoritmo de Shor.
Contém funções matemáticas auxiliares e de processamento de resultados.
"""

import math
from fractions import Fraction
from typing import List, Tuple

def calcular_mdc(a: int, b: int) -> int:
    """Calcula o Máximo Divisor Comum (MDC) entre a e b."""
    return math.gcd(a, b)

def obter_fracao_continua(valor: float, max_denominador: int) -> Tuple[int, int]:
    """
    Aproxima um valor float usando frações contínuas até um denominador máximo.
    Retorna o numerador e denominador da fração aproximada.
    """
    fracao = Fraction(valor).limit_denominator(max_denominador)
    return fracao.numerator, fracao.denominator

def verificar_primo(n: int) -> bool:
    """Verifica se um número n é primo de forma eficiente para números pequenos a médios."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
