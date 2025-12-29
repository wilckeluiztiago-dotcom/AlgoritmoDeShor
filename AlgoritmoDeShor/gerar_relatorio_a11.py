
from fpdf import FPDF
import os

class RelatorioShorVariacao(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Relatório de Execução: Algoritmo de Shor (Variante a=11)', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def gerar_relatorio_variacao():
    pdf = RelatorioShorVariacao()
    pdf.add_page()
    
    # 1. Introdução
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '1. Nova Simulação', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    texto_intro = (
        "Este relatório detalha uma nova execução do Algoritmo de Shor para N = 15, "
        "desta vez utilizando uma base diferente 'a' para a exponenciação modular.\n"
        "O objetivo é observar como a mudança na base afeta o período 'r' e os picos no histograma."
    )
    pdf.multi_cell(0, 6, texto_intro)
    pdf.ln(5)
    
    # 2. Configuração
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '2. Parâmetros', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    pdf.cell(0, 6, "Inteiro alvo (N): 15", 0, 1)
    pdf.cell(0, 6, "Base escolhida 'a': 11", 0, 1)
    pdf.cell(0, 6, "Nota: 11 é coprimo de 15.", 0, 1)
    pdf.ln(5)

    # 3. O Histograma
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '3. Novo Histograma', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    if os.path.exists('histograma.png'):
        pdf.image('histograma.png', x=15, w=180)
        pdf.ln(5)
    else:
        pdf.cell(0, 10, "Erro: Imagem não encontrada.", 0, 1)

    # 4. Explicação Matemática
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '4. Análise dos Resultados', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    texto_explicacao = (
        "Para a = 11 e N = 15:\n"
        "Função modular: f(x) = 11^x mod 15\n"
        "- 11^1 = 11\n"
        "- 11^2 = 121 = 1 (mod 15) -> Pois 15*8 = 120\n\n"
        "Portanto, o período 'r' é 2.\n\n"
        "No histograma, esperamos picos nas fases s/r = s/2: 0/2 e 1/2.\n"
        "Com n=8 (256 estados):\n"
        "- Pico em 0 (fase 0)\n"
        "- Pico em 128 (fase 0.5)\n\n"
        "Comparado à execução anterior (a=7, r=4), vemos menos picos e em posições "
        "diferentes, confirmando a dependência do período em relação à base escolhida."
    )
    pdf.multi_cell(0, 6, texto_explicacao)
    pdf.ln(5)
    
    pdf.multi_cell(0, 6, 
        "Fatores derivados de r=2:\n"
        "mdc(11^(2/2) - 1, 15) = mdc(10, 15) = 5\n"
        "mdc(11^(2/2) + 1, 15) = mdc(12, 15) = 3\n"
        "Sucesso na fatoração."
    )

    pdf.output('relatorio_shor_a11.pdf')
    print("Relatório gerado com sucesso: relatorio_shor_a11.pdf")

if __name__ == "__main__":
    gerar_relatorio_variacao()
