import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.animation import PillowWriter
from typing import Callable


def animate_sort(
    sort_generator: Callable,
    data,
    title,
    filename,
    interval=50,
):
    """
    Gera uma animação visual do funcionamento de um algoritmo de ordenação.

    A função utiliza um gerador de estados do algoritmo de ordenação para
    criar uma animação em formato GIF, onde cada elemento do array é
    representado por uma barra vertical. As barras são atualizadas a cada
    frame conforme o algoritmo avança.

    O gerador pode retornar apenas os valores do array ou uma tupla contendo
    os valores e uma lista de cores para destacar comparações ou trocas.

    Parameters
    ----------
    sort_generator : callable
        Função que recebe uma lista e retorna um gerador de frames do algoritmo
        de ordenação. Cada frame deve ser uma lista de valores ou uma tupla
        (valores, cores).

    data : list[int] or list[float]
        Lista de valores numéricos a serem ordenados e visualizados.

    title : str
        Título exibido no topo da animação.

    filename : str
        Nome do arquivo de saída (ex: "bubble_sort.gif").

    interval : int, optional
        Intervalo entre frames em milissegundos. Valor padrão é 50.

    Returns
    -------
    None
        A função salva a animação no arquivo especificado e não retorna valor.
    """

    # Figura wide
    fig, ax = plt.subplots(figsize=(12, 4))
    fig.patch.set_facecolor("#F5F5F5")
    ax.set_facecolor("#F5F5F5")

    ax.set_title(title, fontsize=14, pad=10)

    # Barras iniciais
    bars = ax.bar(
        range(len(data)),
        data,
        align="edge",
        color="#4C72B0",
        edgecolor="none",
    )

    ax.set_xlim(0, len(data))
    ax.set_ylim(0, max(data) * 1.1)

    # Remover eixos
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    last_frame = None

    # Atualização de frame
    def update(frame):
        nonlocal last_frame

        # frame pode ser só valores ou (valores, cores)
        if isinstance(frame, tuple):
            values, colors = frame
        else:
            values = frame
            colors = ["#4C72B0"] * len(values)

        if last_frame == values:
            return bars

        last_frame = values.copy()

        for bar, val, color in zip(bars, values, colors):
            bar.set_height(val)
            bar.set_color(color)

        return bars

    anim = animation.FuncAnimation(
        fig,
        update,
        frames=sort_generator(data),
        interval=interval,
        repeat=False,
        cache_frame_data=False,
    )

    anim.save(
        filename,
        writer=PillowWriter(fps=1000 // interval),
    )

    plt.close(fig)


def calcular_interval(
    sort_generator: Callable,
    data,
    duracao_ms: int = 12000,
    min_interval: int = 20,
    max_interval: int = 250,
):
    """
    Calcula automaticamente o intervalo ideal entre frames para uma animação
    de algoritmo de ordenação.

    A função estima o número total de frames gerados pelo algoritmo de
    ordenação e ajusta o intervalo entre frames para que a animação tenha
    aproximadamente a duração desejada, respeitando limites mínimo e máximo.

    Parameters
    ----------
    sort_generator : callable
        Função que recebe uma lista e retorna um gerador de frames do algoritmo
        de ordenação.

    data : list[int] ou list[float]
        Lista de valores a serem ordenados.

    duracao_ms : int, opcional
        Duração total desejada da animação em milissegundos.
        Valor padrão é 12000.

    min_interval : int, opcional
        Intervalo mínimo permitido entre frames em milissegundos.
        Valor padrão é 20.

    max_interval : int, opcional
        Intervalo máximo permitido entre frames em milissegundos.
        Valor padrão é 250.

    Returns
    -------
    int
        Intervalo calculado entre frames em milissegundos.
    """
    frames = sum(1 for _ in sort_generator(data.copy()))

    if frames == 0:
        return max_interval

    interval = duracao_ms // frames
    return max(min_interval, min(interval, max_interval))
