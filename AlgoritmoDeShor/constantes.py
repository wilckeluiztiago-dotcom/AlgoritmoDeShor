"""
Módulo de Constantes para o Algoritmo de Shor.
"""

import numpy as np

# Constantes matemáticas
PI = np.pi
DOIS_PI = 2 * np.pi

# Constantes de status
SUCESSO = "SUCESSO"
FALHA = "FALHA"

# Textos de interface (para manter consistência)
MSG_INICIO = "Iniciando Algoritmo de Shor..."
MSG_FIM = "Execução finalizada."
MSG_ENCONTRADO = "Fatores encontrados: {} e {}"
MSG_NAO_ENCONTRADO = "Não foi possível encontrar os fatores nesta tentativa."
