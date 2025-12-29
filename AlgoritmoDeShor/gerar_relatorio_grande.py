
from fpdf import FPDF
import os

class RelatorioShorGrande(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Relatório de Execução: Algoritmo de Shor (Híbrido)', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def gerar_relatorio_grande():
    pdf = RelatorioShorGrande()
    pdf.add_page()
    
    # 1. Introdução
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '1. Introdução', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    texto_intro = (
        "Este relatório apresenta os resultados da tentativa de fatoração do inteiro "
        "N = 24.908.194.199.\n"
        "O sistema utilizou uma abordagem híbrida, iniciando com verificações clássicas "
        "de eficiência antes de recorrer à simulação quântica."
    )
    pdf.multi_cell(0, 6, texto_intro)
    pdf.ln(5)
    
    # 2. Dados da Execução
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '2. Parâmetros e Complexidade', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    pdf.cell(0, 6, "Inteiro alvo (N): 24.908.194.199", 0, 1)
    pdf.cell(0, 6, "Bits necessários (log2 N): ~35 bits", 0, 1)
    pdf.cell(0, 6, "Qubits estimados para Shor: ~70 qubits", 0, 1)
    pdf.ln(5)
    
    pdf.set_text_color(100, 0, 0)
    pdf.multi_cell(0, 6, 
        "NOTA: A simulação de um circuito de ~70 qubits é computacionalmente inviável "
        "em hardware clássico convencional, pois exigiria exabytes de memória RAM para "
        "armazenar o vetor de estados completo (2^70 amplitudes complexas)."
    )
    pdf.set_text_color(0, 0, 0)
    pdf.ln(5)

    # 3. Resultado
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '3. Resultado da Fatoração', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    texto_res = (
        "O algoritmo identificou fatores com sucesso durante a fase de pré-processamento clássico.\n"
        "Esta é uma otimização padrão: antes de gastar recursos quânticos caros, "
        "o computador clássico verifica a divisibilidade por números pequenos."
    )
    pdf.multi_cell(0, 6, texto_res)
    pdf.ln(5)
    
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, "Fatores Encontrados: 7 e 3.558.313.457", 0, 1, 'C')
    pdf.set_font('Arial', '', 11)
    pdf.ln(5)
    
    pdf.cell(0, 6, "Verificação: 7 * 3.558.313.457 = 24.908.194.199", 0, 1)
    pdf.ln(10)

    # 4. Por que não há Histograma Quântico?
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '4. Análise Quântica', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    texto_quantico = (
        "Neste caso específico, a subrotina quântica (Busca de Período) NÃO foi executada.\n\n"
        "Motivos:\n"
        "1. Eficiência: O fator '7' foi encontrado classicamente em milissegundos.\n"
        "2. Limitação de Hardware: O simulador não comportaria o tamanho do registrador necessário.\n\n"
        "Consequentemente, não foi gerado um histograma de medições quânticas, pois o circuito não precisou ser construído."
    )
    pdf.multi_cell(0, 6, texto_quantico)

    pdf.output('relatorio_shor_24908194199.pdf')
    print("Relatório gerado com sucesso: relatorio_shor_24908194199.pdf")

if __name__ == "__main__":
    gerar_relatorio_grande()
