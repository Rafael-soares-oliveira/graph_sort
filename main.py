"""
Execução e análise de algoritmos de ordenação.

Este módulo coordena dois fluxos principais:

1. Benchmark de desempenho:
   - Geração de diferentes conjuntos de dados.
   - Execução de algoritmos de ordenação agrupados por complexidade.
   - Medição de tempo de execução.
   - Exportação dos resultados para um arquivo CSV.

2. Geração de animações:
   - Execução de versões instrumentadas dos algoritmos de ordenação.
   - Criação de animações GIF que ilustram o funcionamento interno
     de cada algoritmo passo a passo.

O módulo atua como ponto de entrada do projeto, integrando geração
de dados, medição de desempenho e visualização.
"""

from src.datasets import (
    gerar_datasets,
    counting_datasets,
    radix_datasets,
    bucket_datasets,
    DatasetConfig,
)
from src.measure_time import medir_tempo
from src.sorts import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    heap_sort,
    shell_sort,
    comb_sort,
    counting_sort,
    radix_sort,
    bucket_sort,
)
from src.animation import animate_sort, calcular_interval
from src.func_sort_animate import (
    bubble_sort_anim,
    selection_sort_anim,
    insertion_sort_anim,
    merge_sort_anim,
    quick_sort_anim,
    heap_sort_anim,
    shell_sort_anim,
    comb_sort_anim,
    counting_sort_anim,
    radix_sort_anim,
    bucket_sort_anim,
)
import csv
import random


def filtrar_datasets(datasets, sufixos):
    """
    Filtra conjuntos de dados com base em sufixos do nome.

    Parameters
    ----------
    datasets : dict
        Dicionário onde as chaves representam nomes de datasets e os
        valores são listas de dados numéricos.

    sufixos : tuple | str
        Tupla contendo os sufixos aceitos para os nomes dos datasets.

    Returns
    -------
    dict
        Novo dicionário contendo apenas os datasets cujos nomes
        terminam com um dos sufixos especificados.
    """
    return {k: v for k, v in datasets.items() if k.endswith(sufixos)}


def executar_grupo(nome_grupo, algoritmos, datasets, resultados_csv):
    """
    Executa um grupo de algoritmos de ordenação sobre um conjunto de datasets
    e registra os tempos de execução.

    Para cada algoritmo do grupo, a função mede o tempo de execução em
    todos os datasets fornecidos e armazena os resultados em uma lista
    estruturada para posterior exportação em CSV.

    Parameters
    ----------
    nome_grupo : str
        Nome descritivo do grupo de algoritmos (ex.: "Quadráticos",
        "Eficientes").

    algoritmos : dict
        Dicionário mapeando o nome do algoritmo para a função de ordenação.

    datasets : dict
        Dicionário de datasets a serem utilizados nos testes.

    resultados_csv : list[dict]
        Lista onde os resultados de tempo serão acumulados.
    """

    for nome_algoritmo, func in algoritmos.items():
        print(f"Executando {nome_grupo}: {nome_algoritmo}")
        resultados = medir_tempo(func, datasets)
        for nome_dataset, tempo in resultados.items():

            resultados_csv.append(
                {
                    "algoritmo": nome_algoritmo,
                    "dataset": nome_dataset,
                    "tempo_segundos": tempo,
                }
            )


def main_sort():
    """
    Executa o benchmark completo dos algoritmos de ordenação.

    A função organiza os algoritmos em grupos de acordo com sua
    complexidade assintótica, gera datasets apropriados para cada grupo,
    mede o tempo de execução e salva os resultados em um arquivo CSV.

    Os resultados são armazenados em ``data/resultados_sort.csv``.

    Returns
    -------
    None
    """

    resultados_csv = []

    # Quadráticos
    config_quad = DatasetConfig(alto=5_000, num_range=100_000)
    datasets_quad = gerar_datasets(config_quad)
    datasets_quad = filtrar_datasets(datasets_quad, ("baixo", "alto"))

    executar_grupo(
        "Quadráticos",
        {
            "Bubble Sort": bubble_sort,
            "Selection Sort": selection_sort,
            "Insertion Sort": insertion_sort,
        },
        datasets_quad,
        resultados_csv,
    )

    # Intermediários
    config_inter = DatasetConfig(alto=50_000, num_range=100_000)
    datasets_inter = gerar_datasets(config_inter)

    executar_grupo(
        "Intermediários",
        {
            "Shell Sort": shell_sort,
            "Comb Sort": comb_sort,
        },
        datasets_inter,
        resultados_csv,
    )

    # Eficientes
    config_eff = DatasetConfig(alto=200_000, num_range=100_000)
    datasets_eff = gerar_datasets(config_eff)

    executar_grupo(
        "Eficientes",
        {
            "Merge Sort": merge_sort,
            "Quick Sort": quick_sort,
            "Heap Sort": heap_sort,
        },
        datasets_eff,
        resultados_csv,
    )

    # Lineares
    config_linear = DatasetConfig(alto=200_000, num_range=100_000)

    executar_grupo(
        "Counting Sort",
        {"Counting Sort": counting_sort},
        counting_datasets(config_linear),
        resultados_csv,
    )

    executar_grupo(
        "Radix Sort",
        {"Radix Sort": radix_sort},
        radix_datasets(config_linear),
        resultados_csv,
    )

    executar_grupo(
        "Bucket Sort",
        {"Bucket Sort": bucket_sort},
        bucket_datasets(config_linear),
        resultados_csv,
    )

    # CSV
    with open("data/resultados_sort.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["algoritmo", "dataset", "tempo_segundos"]
        )
        writer.writeheader()
        writer.writerows(resultados_csv)

    print("Concluído execução dos algoritmos.")


def main_animation():
    """
    Gera animações GIF ilustrando o funcionamento dos algoritmos de ordenação.

    A função cria bases de dados adequadas para cada tipo de algoritmo
    (comparativos, lineares e bucket), calcula automaticamente o intervalo
    ideal entre frames e gera animações utilizando versões instrumentadas
    dos algoritmos baseadas em geradores e ``yield``.

    As animações são salvas no diretório ``data/``.

    Returns
    -------
    None
    """

    rng = random.Random(42)

    # Base para sorts por comparação (inteiros positivos)
    base_comparacao = [rng.randint(1, 200) for _ in range(30)]

    # Base para counting/radix (inteiros não negativos, range controlado)
    base_inteiros = [rng.randint(0, 300) for _ in range(30)]

    # Base para bucket (floats em [0, 1))
    base_bucket = [rng.random() for _ in range(30)]

    animacoes = [
        ("bubble_sort", bubble_sort_anim, base_comparacao),
        ("selection_sort", selection_sort_anim, base_comparacao),
        ("insertion_sort", insertion_sort_anim, base_comparacao),
        ("shell_sort", shell_sort_anim, base_comparacao),
        ("comb_sort", comb_sort_anim, base_comparacao),
        ("merge_sort", merge_sort_anim, base_comparacao),
        ("quick_sort", quick_sort_anim, base_comparacao),
        ("heap_sort", heap_sort_anim, base_comparacao),
        ("counting_sort", counting_sort_anim, base_inteiros),
        ("radix_sort", radix_sort_anim, base_inteiros),
        ("bucket_sort", bucket_sort_anim, base_bucket),
    ]

    for nome, algoritmo, base in animacoes:
        data = base.copy()

        interval = calcular_interval(algoritmo, data)

        print(f"Gerando animação: {nome}")

        animate_sort(
            sort_generator=algoritmo,
            data=data,
            title=nome.replace("_", " ").title() + " Algorithm",
            filename=f"data/{nome}.gif",
            interval=interval,
        )

    print("Animações geradas.")


if __name__ == "__main__":
    main_sort()
    main_animation()
