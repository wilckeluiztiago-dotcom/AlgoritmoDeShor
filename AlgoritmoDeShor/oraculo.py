"""
Módulo do Oráculo para Exponenciação Modular.
Implementa o operador unitário U^x |y> = |a^x * y mod N>.
"""

from qiskit import QuantumCircuit

def c_amod15(a: int, potencia: int) -> QuantumCircuit:
    """
    Implementação específica otimizada para modular exponenciação mod 15.
    Esta é uma implementação de referência comum para demonstrações.
    Retorna o portal controlado U^(2^p) para a base 'a'.
    """
    if a not in [2, 7, 8, 11, 13]:
        raise ValueError("Para N=15, 'a' deve ser coprimo (2, 7, 8, 11, 13).")
        
    U = QuantumCircuit(4)
    
    # Implementações baseadas nas propriedades matemáticas específicas de N=15
    for _ in range(potencia):
        if a == 2:
            U.swap(0, 1)
            U.swap(1, 2)
            U.swap(2, 3)
        elif a == 7:
            U.swap(0, 1)
            U.swap(1, 2)
            U.swap(2, 3)
            U.x(0)
            U.x(1)
            U.x(2)
            U.x(3)
        elif a == 8:
            U.swap(0, 1)
            U.swap(1, 2)
            U.swap(2, 3)
        elif a == 11:
            U.swap(0, 2)
            U.swap(1, 3)
        elif a == 13:
            U.swap(0, 1)
            U.swap(1, 2)
            U.swap(2, 3)
            U.x(0)
            U.x(1)
            U.x(2)
            U.x(3)
            
    U = U.to_gate()
    U.name = f"{a}^{potencia} mod 15"
    c_U = U.control()
    return c_U

def criar_oraculo_modular(N: int, a: int, n_contagem: int) -> QuantumCircuit:
    """
    Gera o circuito completo de exponenciação modular controlada para uso na estimação de fase.
    NOTA: Implementar um oráculo genérico para qualquer N é extremamente complexo em nível de porta.
    Para fins deste projeto, focaremos no N=15 que é o padrão da literatura para simulação,
    mas a estrutura permite expansão.
    """
    # Se N é 15, usamos a otimização
    if N == 15:
        # Precisamos de um circuito que aplique portas controladas em sequência
        # O registro de contagem tem n_contagem qubits
        # O registro alvo tem 4 qubits (para representar até 15)
        qc = QuantumCircuit(n_contagem + 4)
        
        # Aplicar as operações controladas
        # Para cada qubit de controle i (de 0 a n_contagem-1), aplicamos a^(2^i) mod N
        for q in range(n_contagem):
            u_gate = c_amod15(a, 2**q)
            # O gate u_gate espera controle e alvo. 
            # No Qiskit, append aceita uma lista de qubits: [controle, alvo0, alvo1, ...]
            # O controle é o qubit 'q' do registrador de contagem
            # Os alvos são os qubits n_contagem até n_contagem+3
            qubits_alvo = [q] + [i + n_contagem for i in range(4)]
            qc.append(u_gate, qubits_alvo)
            
        return qc
    else:
        # Para outros N, levantamos um erro por enquanto ou poderíamos usar uma aproximação unitária
        # Se tivéssemos que fazer genérico, seria necessário construir um circuito aritmético completo
        raise NotImplementedError("A implementação otimizada de portas quânticas atualmente suporta apenas N=15 para demonstração.")
