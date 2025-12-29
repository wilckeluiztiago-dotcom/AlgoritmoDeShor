"""
Módulo de Construção do Circuito para o Algoritmo de Shor.
Combina Inicialização, Oráculo (Exponenciação Modular) e QFT Inversa.
"""

from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qft import criar_qft_inversa
from oraculo import criar_oraculo_modular

def construir_circuito_shor(N: int, a: int, n_contagem: int = 8) -> QuantumCircuit:
    """
    Constrói o circuito quântico completo para o algoritmo de Shor.
    
    Args:
        N (int): O número a ser fatorado.
        a (int): O número coprimo escolhido.
        n_contagem (int): Número de qubits para o registrador de contagem (precisão da fase).
                          Para N=15, 8 qubits (2*n) é suficiente para boa precisão, mas 4 pode bastar para demo simples.
                          Usaremos 8 por padrão.
    
    Returns:
        QuantumCircuit: O circuito Qiskit pronto para execução.
    """
    
    # 1. Definir os registros
    # Registro de contagem (onde lemos a fase) - tamanho n_contagem
    reg_contagem = QuantumRegister(n_contagem, name='contagem')
    
    # Registro auxiliar (onde ocorre a exponenciação modular) - tamanho 4 para N=15
    # Generalizando: precisa de n_bits tal que 2^n_bits > N
    n_auxiliar = N.bit_length()
    reg_auxiliar = QuantumRegister(n_auxiliar, name='auxiliar')
    
    # Registro clássico para medir a contagem
    reg_medicao = ClassicalRegister(n_contagem, name='medicao')
    
    circuito = QuantumCircuit(reg_contagem, reg_auxiliar, reg_medicao)
    
    # 2. Inicialização
    # Qubits de contagem em superposição (Hadamard)
    for i in range(n_contagem):
        circuito.h(reg_contagem[i])
        
    # Qubit auxiliar deve começar em |1> (que representa o inteiro 1 em binário)
    # Como o estado inicial é |0...0>, aplicamos X no qubit menos significativo do reg auxiliar
    circuito.x(reg_auxiliar[0])
    
    # 3. Exponenciação Modular Controlada (Oráculo)
    # Como o oráculo foi feito para receber um circuito e dar append, precisamos
    # adaptar a chamada. O nosso criar_oraculo_modular retorna um circuito "bloco".
    # Vamos compor esse bloco no nosso circuito principal.
    
    # NOTA: O oraculo atual assume N=15 e usa n_auxiliar=4. O n_contagem passado aqui deve bater.
    qc_oraculo = criar_oraculo_modular(N, a, n_contagem)
    
    # Adicionamos o oráculo ao circuito. Ele opera em TODOS os qubits (contagem + auxiliar)
    # A ordem dos wires no compose deve casar.
    circuito.compose(qc_oraculo, qubits=range(n_contagem + n_auxiliar), inplace=True)
    
    # 4. QFT Inversa
    # Aplicada apenas no registrador de contagem
    qft_inv = criar_qft_inversa(n_contagem)
    # compose no registrador de contagem
    circuito.compose(qft_inv, qubits=range(n_contagem), inplace=True)
    
    # 5. Medição
    # Medimos o registro de contagem
    circuito.measure(reg_contagem, reg_medicao)
    
    return circuito
