import time


def medir_tempo(sort_func, datasets):
    """
    Mede o tempo de execução de um algoritmo de ordenação em múltiplos datasets.

    A função executa o algoritmo de ordenação fornecido sobre cópias dos
    datasets, garantindo que os dados originais não sejam modificados.
    O tempo de execução é medido utilizando ``time.perf_counter`` para
    maior precisão.

    Parameters
    ----------
    sort_func : callable
        Função de ordenação a ser avaliada. Deve receber uma lista como
        argumento e ordenar os dados in-place.

    datasets : dict
        Dicionário onde as chaves representam os nomes dos datasets e os
        valores são listas de dados numéricos a serem ordenados.

    Returns
    -------
    dict
        Dicionário mapeando o nome de cada dataset para o tempo de execução
        do algoritmo em segundos.
    """

    resultados = {}

    for nome, dados in datasets.items():
        dados_copia = list(dados)  # mais rápido que deepcopy para listas simples

        inicio = time.perf_counter()
        sort_func(dados_copia)
        fim = time.perf_counter()

        resultados[nome] = fim - inicio

    return resultados
