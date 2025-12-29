"""
Módulo da Transformada de Fourier Quântica (QFT).
Implementa a QFT e, principalmente, a QFT Inversa necessária para o algoritmo de Shor.
"""

import numpy as np
from qiskit import QuantumCircuit
from constantes import PI

def criar_qft(n_qubits: int) -> QuantumCircuit:
    """
    Cria um circuito implementando a Transformada de Fourier Quântica em n_qubits.
    """
    circuito = QuantumCircuit(n_qubits, name='QFT')
    
    for i in range(n_qubits):
        circuito.h(i)
        for j in range(i + 1, n_qubits):
            # Rotação controlada de fase
            # O ângulo é pi / 2^(j-i)
            comprimento = j - i
            angulo = PI / (2 ** comprimento)
            circuito.cp(angulo, j, i)
            
    # Trocas (swaps) no final para corrigir a ordem dos qubits
    for i in range(n_qubits // 2):
        circuito.swap(i, n_qubits - i - 1)
        
    return circuito

def criar_qft_inversa(n_qubits: int) -> QuantumCircuit:
    """
    Cria o circuito da QFT Inversa.
    Geralmente obtida invertendo a QFT.
    """
    # A QFT inversa nada mais é que a QFT com as rotações negativas e ordem reversa,
    # ou simplesmente o inverso do objeto QFT do Qiskit.
    # Aqui construímos explicitamente para controle total.
    
    qft = criar_qft(n_qubits)
    # O método .inverse() do Qiskit gera o circuito adjunto
    qft_inv = qft.inverse()
    qft_inv.name = 'QFT_Inversa'
    return qft_inv
