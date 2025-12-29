
from fpdf import FPDF
import os

class RelatorioShor(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Relatório de Execução: Algoritmo de Shor', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def gerar_relatorio():
    pdf = RelatorioShor()
    pdf.add_page()
    
    # 1. Introdução
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '1. Introdução', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    texto_intro = (
        "Este relatório apresenta os resultados da simulação do Algoritmo de Shor "
        "para a fatoração do inteiro N = 15.\n"
        "O algoritmo utilizou um circuito quântico simulado para encontrar o período 'r' "
        "da função modular f(x) = a^x mod N."
    )
    pdf.multi_cell(0, 6, texto_intro)
    pdf.ln(5)
    
    # 2. Configuração
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '2. Parâmetros da Execução', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    pdf.cell(0, 6, "Inteiro alvo (N): 15", 0, 1)
    pdf.cell(0, 6, "Base aleatória 'a': 7", 0, 1)
    pdf.cell(0, 6, "Qubits de contagem: 8", 0, 1)
    pdf.cell(0, 6, "Total de Qubits: 12 (8 contagem + 4 auxiliar)", 0, 1)
    pdf.cell(0, 6, "Shots (simulações): 1024", 0, 1)
    pdf.ln(5)

    # 3. O Histograma
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '3. Análise do Histograma', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    texto_hist = (
        "O histograma abaixo mostra a distribuição das medições do registrador de contagem "
        "após a Transformada de Fourier Quântica Inversa (IQFT)."
    )
    pdf.multi_cell(0, 6, texto_hist)
    pdf.ln(5)
    
    # Inserir imagem
    if os.path.exists('histograma.png'):
        pdf.image('histograma.png', x=15, w=180)
        pdf.ln(5)
    else:
        pdf.set_text_color(255, 0, 0)
        pdf.cell(0, 10, "ERRO: Imagem 'histograma.png' não encontrada.", 0, 1)
        pdf.set_text_color(0, 0, 0)

    # 4. Explicação
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '4. Interpretação dos Picos', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    texto_explicacao = (
        "O Algoritmo de Shor utiliza a Interferência Construtiva para amplificar as probabilidades "
        "dos estados que estimam a fase 's/r', onde 'r' é o período procurado e 's' é um inteiro qualquer.\n\n"
        "Com a = 7 e N = 15, o período real é r = 4.\n"
        "As fases esperadas são s/4: 0/4, 1/4, 2/4 e 3/4.\n\n"
        "No histograma:\n"
        "- Os picos correspondem a estas fases multiplicadas por 2^n (n=8).\n"
        "- 2^8 = 256.\n"
        "- Esperamos picos em: 0, 64 (0.25 * 256), 128 (0.5 * 256) e 192 (0.75 * 256).\n\n"
        "Ao medir esses valores, aplicamos a expansão em frações contínuas para recuperar o denominador 'r'. "
        "Qualquer um desses picos (exceto o 0) nos daria r=4 ou um fator de r."
    )
    pdf.multi_cell(0, 6, texto_explicacao)
    pdf.ln(5)
    
    # 5. Conclusão
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '5. Conclusão', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    pdf.multi_cell(0, 6, 
        "A presença clara destes picos confirma que o computador quântico (simulado) "
        "identificou corretamente a periodicidade da função modular. "
        "A partir de r=4, calculamos mdc(7^(4/2) ± 1, 15) -> mdc(49 ± 1, 15), revelando os fatores 3 e 5."
    )

    pdf.output('relatorio_shor.pdf')
    print("Relatório gerado com sucesso: relatorio_shor.pdf")

if __name__ == "__main__":
    gerar_relatorio()
