"""
Módulo de Visualização.
Gera gráficos dos resultados.
"""

import matplotlib.pyplot as plt
from qiskit.visualization import plot_histogram

def salvar_histograma(contagens: dict, nome_arquivo: str = "histograma.png"):
    """
    Gera e salva o histograma das medições quânticas.
    """
    # A função plot_histogram retorna uma figura matplotlib
    fig = plot_histogram(contagens)
    fig.savefig(nome_arquivo)
    print(f"Histograma salvo em: {nome_arquivo}")

def desenhar_circuito(circuito, nome_arquivo: str = "circuito.png"):
    """
    Desenha o circuito quântico e salva em arquivo.
    """
    circuito.draw(output='mpl', filename=nome_arquivo)
    print(f"Diagrama do circuito salvo em: {nome_arquivo}")
