"""
Módulo de Exceções Personalizadas para o Algoritmo de Shor.
"""

class ErroAlgoritmoShor(Exception):
    """Classe base para exceções no Algoritmo de Shor."""
    pass

class ErroEntradaInvalida(ErroAlgoritmoShor):
    """Levantada quando a entrada fornecida para fatoração é inválida (ex: número par, menor que 15)."""
    pass

class ErroExecucaoQuantica(ErroAlgoritmoShor):
    """Levantada quando ocorre um erro durante a simulação ou execução do circuito quântico."""
    pass

class ErroFatoracaoFalhou(ErroAlgoritmoShor):
    """Levantada quando o algoritmo não consegue encontrar fatores pro N dado após tentativas."""
    pass
