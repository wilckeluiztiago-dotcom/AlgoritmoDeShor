"""
Arquivo Principal de Execução.
"""

import sys
from config import CONFIGURACAO_PADRAO
from shor import AlgoritmoShor
from visualizacao import salvar_histograma

def main():
    print("=== Algoritmo de Shor (Simulação Quântica em Python) ===")
    print("Autor: Luiz Tiago Wilcke")
    
    # Número padrão para demonstração: 15
    # Simular computadores quânticos atuais só conseguem números pequenos
    try:
        entrada = input("Digite um número inteiro ímpar para fatorar (recomendado: 15): ")
        if not entrada:
            N = 15
        else:
            N = int(entrada)
    except ValueError:
        print("Entrada inválida. Usando N = 15.")
        N = 15

    print(f"\nTentando fatorar N = {N} ...")
    
    shor = AlgoritmoShor(N, CONFIGURACAO_PADRAO)
    
    try:
        fatores = shor.executar()
        
        if fatores:
            print(f"\n>>> SUCESSO! Fatores encontrados: {fatores[0]} e {fatores[1]}")
            print(f"Verificação: {fatores[0]} * {fatores[1]} = {fatores[0] * fatores[1]}")
        else:
            print("\n>>> FALHA. O algoritmo não encontrou os fatores nesta execução.")
            
        # Salvar resultados visuais se houver dados
        if 'contagens' in shor.resultados:
            salvar_histograma(shor.resultados['contagens'])
            
    except Exception as e:
        print(f"\nERRO CRÍTICO: {e}")

if __name__ == "__main__":
    main()
