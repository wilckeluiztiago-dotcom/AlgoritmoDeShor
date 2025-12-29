"""
Módulo Clássico para o Algoritmo de Shor.
Lida com as partes não-quânticas do algoritmo: verificação de paridade, potencias de primos, etc.
"""

import random
from typing import Optional
from utilitarios import calcular_mdc, verificar_primo

def selecionar_a(N: int) -> int:
    """
    Seleciona um número aleatório 'a' tal que 1 < a < N.
    """
    # Em implementações reais ou demonstrações, as vezes fixamos 'a' para garantir resultados reprodutíveis,
    # mas a teoria pede um 'a' aleatório.
    return random.randint(2, N - 1)

def verificar_fator_trivial(N: int, a: int) -> Optional[int]:
    """
    Verifica se mdc(a, N) já é um fator não trivial.
    Retorna o fator se encontrado, ou None se mdc(a, N) == 1.
    """
    mdc = calcular_mdc(a, N)
    if 1 < mdc < N:
        return mdc
    return None

def obter_fatores_do_periodo(N: int, a: int, r: int) -> Optional[tuple[int, int]]:
    """
    Tenta obter fatores de N dado o período 'r' encontrado na parte quântica.
    Baseado na propriedade: a^r ≡ 1 (mod N) => (a^(r/2) - 1)(a^(r/2) + 1) ≡ 0 (mod N).
    """
    if r % 2 != 0:
        # Se r for ímpar, o método falha nesta iteração
        return None
    
    # Calcular x = a^(r/2) mod N
    # pow(base, exp, mod) é eficiente para isso
    x = pow(a, r // 2, N)
    
    if x == N - 1:
        # Se x ≡ -1 (mod N), então é um caso trivial falho
        return None
    
    # Calcular os possíveis fatores usando MDC
    # f1 = mdc(x - 1, N)
    # f2 = mdc(x + 1, N)
    f1 = calcular_mdc(x - 1, N)
    f2 = calcular_mdc(x + 1, N)
    
    # Verificar se algum deles é um fator não trivial
    fatores = []
    if 1 < f1 < N:
        fatores.append(f1)
    if 1 < f2 < N:
        fatores.append(f2)
        
    if fatores:
        # Retorna o par de fatores encontrados (pode ser o mesmo se N for quadrado perfeito, ou complementares)
        # Se achou só um, o outro é N // fator
        fator1 = fatores[0]
        fator2 = N // fator1
        return (fator1, fator2)
        
    return None

def verificar_pequenos_fatores(N: int, limite: int = 1000) -> Optional[int]:
    """
    Verifica se N tem algum fator primo pequeno por divisão por tentativa.
    Útil para evitar rodar algoritmos caros (shor) para números com fatores óbvios.
    """
    if N <= 1:
        return None
        
    # Verificar primos pequenos
    primos_iniciais = [2, 3, 5]
    for p in primos_iniciais:
        if N % p == 0:
            return p
            
    # Verificar ímpares até o limite
    for i in range(7, list(range(limite + 1))[-1] + 1, 2):
        if N % i == 0:
            return i
    
    return None
