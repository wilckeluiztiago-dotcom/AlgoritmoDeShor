"""
Módulo Principal do Algoritmo de Shor.
Coordena a execução entre partes clássicas e quânticas.
"""

from qiskit_aer import Aer
from qiskit import transpile
from qiskit.visualization import plot_histogram
from constantes import *
from config import CONFIGURACAO_PADRAO
from excecoes import *
from utilitarios import *
from classico import *
from circuito import construir_circuito_shor

class AlgoritmoShor:
    def __init__(self, N: int, configuracao=CONFIGURACAO_PADRAO):
        self.N = N
        self.config = configuracao
        self.resultados = {}
        
    def executar(self):
        """
        Executa o algoritmo completo para tentar fatorar N.
        """
        if self.config.verbose:
            print(f"Iniciando fatoração para N = {self.N}")
            
        # 1. Checagem Clássica: Se N é par
        if self.N % 2 == 0:
            print(f"N é par. Fatores: 2 e {self.N//2}")
            return (2, self.N//2)
            
        # 2. Checagem Clássica: Se N é potência de primo (simplificado)
        if verificar_primo(self.N):
            raise ErroEntradaInvalida(f"{self.N} é um número primo.")
            
        # 3. Checagem Clássica: Fatores pequenos (adição robusta)
        # Números grandes em computadores quânticos reais ou simulados são caros.
        # Sempre limpamos fatores pequenos classicamente.
        # PARA DEMO: Pulamos isso se N=15 para forçar o uso quântico
        if self.N != 15:
            fator_pequeno = verificar_pequenos_fatores(self.N)
            if fator_pequeno:
                 print(f"Fator pequeno encontrado classicamente: {fator_pequeno}")
                 return (fator_pequeno, self.N // fator_pequeno)

        # 4. Escolher 'a' aleatório
        # Para demonstração e estabilidade com nosso oráculo limitado, tentaremos a=7 para N=15 se possível
        a = selecionar_a(self.N) 
        if self.N == 15 and a not in [2, 7, 8, 11, 13]:
             # Forçar um 'a' que funciona com nosso oráculo otimizado se for N=15
             print("Ajustando 'a' para 11 para demonstração com N=15 (Varied).")
             a = 11
             
        if self.config.verbose:
            print(f"Valor aleatório 'a' escolhido: {a}")
            
        # 4. Verificar fator trivial com MDC
        fator_trivial = verificar_fator_trivial(self.N, a)
        if fator_trivial:
            print(f"Sorte! Fator encontrado classicamente via MDC: {fator_trivial}")
            return (fator_trivial, self.N // fator_trivial)
            
        # 5. Parte Quântica: Encontrar o período 'r'
        try:
            r = self._encontrar_periodo_quantico(a)
        except Exception as e:
            raise ErroExecucaoQuantica(f"Falha na execução quântica: {str(e)}")
            
        if not r:
            if self.config.verbose:
                print("Falha ao determinar o período r.")
            return None
            
        if self.config.verbose:
            print(f"Período r encontrado: {r}")
            
        # 6. Pós-processamento Clássico
        fatores = obter_fatores_do_periodo(self.N, a, r)
        
        if fatores:
            return fatores
        else:
            if self.config.verbose:
                print("Não foi possível derivar fatores a partir do período encontrado.")
            return None

    def _encontrar_periodo_quantico(self, a: int) -> int:
        """
        Executa a subrotina quântica de estimação de fase.
        """
        # Configurar circuito
        # Precisão de n_contagem = 8 qubits é suficiente para N=15 (2*4 bits)
        n_contagem = 8 
        circuito = construir_circuito_shor(self.N, a, n_contagem)
        
        # Executar no simulador
        backend = Aer.get_backend(self.config.backend_nome)
        
        # Transpilar o circuito para o backend
        t_circuito = transpile(circuito, backend)
        
        # Executar
        job = backend.run(t_circuito, shots=self.config.numero_shots)
        result = job.result()
        contagens = result.get_counts()
        self.resultados['contagens'] = contagens # Salvar para visualização
        
        # Pós-processamento das medições para estimar a fase
        # Pegamos os estados mais prováveis
        fases_provaveis = []
        for output_bin, count in contagens.items():
            # A medição é um inteiro que representa (2^n_contagem * fase)
            # Precisamos converter binário para int e dividir por 2^n_contagem
            fase_medida = int(output_bin, 2) / (2**n_contagem)
            fases_provaveis.append((fase_medida, count))
            
        # Ordenar por contagem decrescente
        fases_provaveis.sort(key=lambda x: x[1], reverse=True)
        
        # Tentar extrair o período r das fases mais dominantes (excluindo fase 0)
        for fase, _ in fases_provaveis:
            if fase == 0:
                continue
                
            # Expansão em fração contínua para achar r aproximado
            # fase ≈ s/r
            numerador, r_candidato = obter_fracao_continua(fase, self.N)
            
            if self.config.verbose:
                print(f"Fase medida: {fase:.4f} -> Fração: {numerador}/{r_candidato} -> Candidato r: {r_candidato}")
                
            # Verificar se é o período correto: a^r ≡ 1 (mod N)
            if pow(a, r_candidato, self.N) == 1:
                return r_candidato
            
            # Algumas vezes r é múltiplo do r_candidato (ex: 2*r_candidato)
            # Tentativa simplificada de dobrar
            if pow(a, r_candidato * 2, self.N) == 1:
                 return r_candidato * 2
                 
        return 0
