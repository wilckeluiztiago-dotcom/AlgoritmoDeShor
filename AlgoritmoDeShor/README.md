# Algoritmo de Shor em Python

Este projeto implementa o Algoritmo de Shor para fatoração de números inteiros utilizando computação quântica simulada. O código é escrito em Python utilizando a biblioteca **Qiskit** e está totalmente documentado em português.

**Autor:** Luiz Tiago Wilcke

## Fundamentação Matemática

O Algoritmo de Shor oferece um ganho exponencial sobre algoritmos clássicos de fatoração (como o General Number Field Sieve) ao reduzir o problema de fatoração à busca de período de uma função.

### 1. O Problema
Dado um número inteiro composto $N$, queremos encontrar um fator não trivial de $N$. 
O algoritmo se baseia na função modular: 
$$f(x) = a^x \pmod N$$
Onde $a$ é um inteiro aleatório tal que $1 < a < N$ e $\text{mdc}(a, N) = 1$.

### 2. Busca de Período (Quantum Order Finding)
A função $f(x)$ é periódica, ou seja, existe um menor inteiro $r > 0$ tal que:
$$f(x + r) = f(x) \implies a^r \equiv 1 \pmod N$$
Encontrar este período $r$ classicamente é difícil, mas quantum computadores podem fazer isso eficientemente.

### 3. Estimativa de Fase (Phase Estimation)
Utilizamos a Transformada de Fourier Quântica (QFT) para estimar a fase $\phi$ na equação de autovalor:
$$U|y\rangle = e^{2\pi i \phi} |y\rangle$$
No algoritmo de Shor, a fase $\phi$ está relacionada ao período $r$ por:
$$\phi \approx \frac{s}{r}$$
Onde $s$ é um inteiro entre $0$ e $r-1$. O circuito quântico produz uma medição que, com alta probabilidade, é uma aproximação de $\frac{s}{r}$.

### 4. Frações Contínuas
O valor medido (após a QFT inversa) é um número binário que representa a fração:
$$\frac{\text{medida}}{2^n} \approx \frac{s}{r}$$
Utilizamos a expansão em Frações Contínuas para recuperar o denominador $r$ exato a partir desta aproximação racional.

### 5. Fatoração Clássica
Uma vez encontrado o período $r$ (se for par), calculamos os fatores via MDC:
$$\text{Fatores} = \text{mdc}(a^{r/2} \pm 1, N)$$

## Estrutura do Projeto

O projeto é modularizado para facilitar o entendimento de cada componente do algoritmo:

*   **`main.py`**: Ponto de entrada para executar o algoritmo via terminal.
*   **`shor.py`**: Contém a lógica principal (`AlgoritmoShor`) que coordena as partes clássicas e quânticas.
*   **`circuito.py`**: Constrói o circuito quântico (inicialização, oráculo, QFT inversa).
*   **`oraculo.py`**: Implementa a exponenciação modular quântica ($U|y\rangle = |a^x y \pmod N\rangle$). Otimizado para $N=15$.
*   **`qft.py`**: Implementa a Transformada de Fourier Quântica Inversa (IQFT).
*   **`classico.py`**: Lógica clássica (MDC, verificação de primos, pós-processamento de frações contínuas).
*   **`utilitarios.py`**: Funções matemáticas auxiliares.
*   **`config.py`**: Configurações globais (número de shots, backend).
*   **`constantes.py`**: Constantes matemáticas e textos.
*   **`visualizacao.py`**: Geração de histogramas e desenhos de circuitos.

## Pré-requisitos

*   Python 3.7+
*   Bibliotecas listadas em `requirements.txt`

## Instalação

execute:

```bash
pip install -r requirements.txt
```

## Como Usar

Execute o arquivo principal:

```bash
python main.py
```

Siga as instruções na tela. Para a melhor demonstração da simulação quântica (que é muito custosa para números grandes), recomenda-se usar o valor padrão **15**.

## Exemplo de Saída

```text
Tentando fatorar N = 15 ...
Valor aleatório 'a' escolhido: 7
Período r encontrado: 4
>>> SUCESSO! Fatores encontrados: 3 e 5
```

Um histograma das medições será salvo como `histograma.png`.
