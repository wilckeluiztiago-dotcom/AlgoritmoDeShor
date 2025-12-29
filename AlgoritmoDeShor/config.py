"""
Módulo de Configuração para o Algoritmo de Shor.
Define parâmetros globais para a execução do circuito quântico.
"""

from dataclasses import dataclass

@dataclass
class Configuracao:
    """
    Classe para armazenar as configurações de execução.
    
    Atributos:
        numero_shots (int): Número de vezes que o circuito será executado (shots).
        backend_nome (str): Nome do backend do Qiskit a ser utilizado (padrao: 'qasm_simulator').
        visualizar_circuito (bool): Se verdadeiro, gera e salva o desenho do circuito.
        verbose (bool): Se verdadeiro, imprime mensagens detalhadas durante a execução.
    """
    numero_shots: int = 1024
    backend_nome: str = 'qasm_simulator'
    visualizar_circuito: bool = True
    verbose: bool = True

# Instância global de configuração padrão
CONFIGURACAO_PADRAO = Configuracao()
