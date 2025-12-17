# Algoritmos de ordenação instrumentados para animação
# Cada função é um gerador que produz o estado da lista a cada passo relevante

BASE_COLOR = "#4C72B0"  # azul
ACTIVE_COLOR = "#DD8452"  # laranja (destaque)


def bubble_sort_anim(data):
    """
    Gerador que executa o Bubble Sort produzindo estados intermediários
    da lista para animação.

    A cada comparação entre elementos adjacentes, a função utiliza
    ``yield`` para emitir o estado atual da lista juntamente com uma
    lista de cores que destaca os elementos ativos da comparação.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada. A lista é modificada in-place.

    Yields
    ------
    tuple
        Um par ``(data, colors)``, onde ``data`` representa o estado atual
        da lista e ``colors`` indica visualmente os elementos comparados
        no frame da animação.
    """
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            colors = [BASE_COLOR] * n
            colors[j] = colors[j + 1] = ACTIVE_COLOR

            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]

            yield data, colors


def selection_sort_anim(data):
    """
    Gerador do algoritmo Selection Sort instrumentado para animação.

    A função utiliza ``yield`` para emitir o estado da lista a cada
    comparação e após cada troca do menor elemento encontrado.
    Cada frame representa um passo relevante do algoritmo.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada. A lista é modificada in-place.

    Yields
    ------
    tuple
        Um par ``(data, colors)``, onde ``colors`` destaca o índice atual,
        o candidato a mínimo e o elemento sendo comparado.
    """
    n = len(data)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            colors = [BASE_COLOR] * n
            colors[i] = ACTIVE_COLOR
            colors[j] = ACTIVE_COLOR
            colors[min_idx] = ACTIVE_COLOR

            if data[j] < data[min_idx]:
                min_idx = j

            yield data, colors

        data[i], data[min_idx] = data[min_idx], data[i]
        yield data, colors


def insertion_sort_anim(data):
    """
    Gerador do algoritmo Insertion Sort com emissão de frames via ``yield``.

    A cada deslocamento de elementos durante a inserção, a função
    produz um novo frame representando o estado intermediário da lista.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada. A lista é modificada in-place.

    Yields
    ------
    tuple
        Um par ``(data, colors)``, onde os elementos envolvidos na
        inserção são destacados visualmente.
    """

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and data[j] > key:
            colors = [BASE_COLOR] * len(data)
            colors[j] = colors[j + 1] = ACTIVE_COLOR

            data[j + 1] = data[j]
            j -= 1
            yield data, colors

        data[j + 1] = key
        yield data, colors


def shell_sort_anim(data):
    """
    Gerador do algoritmo Shell Sort instrumentado para animação.

    A função utiliza ``yield`` para emitir o estado da lista a cada
    movimentação causada pelo gap atual, permitindo visualizar
    o efeito das comparações espaçadas.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada. A lista é modificada in-place.

    Yields
    ------
    tuple
        Um par ``(data, colors)``, onde os elementos comparados pelo
        gap atual são destacados.
    """

    n = len(data)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = data[i]
            j = i

            while j >= gap and data[j - gap] > temp:
                colors = [BASE_COLOR] * n
                colors[j] = colors[j - gap] = ACTIVE_COLOR

                data[j] = data[j - gap]
                j -= gap
                yield data, colors

            data[j] = temp
            yield data, colors

        gap //= 2


def comb_sort_anim(data):
    """
    Gerador do algoritmo Comb Sort com geração de frames via ``yield``.

    A cada comparação entre elementos separados pelo gap atual,
    a função emite um frame representando o estado da lista.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada. A lista é modificada in-place.

    Yields
    ------
    tuple
        Um par ``(data, colors)``, onde os elementos comparados pelo
        gap são destacados visualmente.
    """

    n = len(data)
    gap = n
    shrink = 1.3
    sorted_flag = False

    while not sorted_flag:
        gap = int(gap / shrink)
        if gap <= 1:
            gap = 1
            sorted_flag = True

        i = 0
        while i + gap < n:
            colors = [BASE_COLOR] * n
            colors[i] = colors[i + gap] = ACTIVE_COLOR

            if data[i] > data[i + gap]:
                data[i], data[i + gap] = data[i + gap], data[i]
                sorted_flag = False

            yield data, colors
            i += 1


def merge_sort_anim(data):
    """
    Gerador do algoritmo Merge Sort instrumentado para animação.

    A função utiliza recursão combinada com ``yield from`` para
    propagar os frames gerados durante o processo de merge.
    Cada escrita no array principal gera um novo frame.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada. A lista é modificada in-place.

    Yields
    ------
    tuple
        Um par ``(data, colors)``, onde o índice atualmente sendo
        sobrescrito durante o merge é destacado.
    """

    def merge_sort_recursive(start, end):
        if end - start > 1:
            mid = (start + end) // 2
            yield from merge_sort_recursive(start, mid)
            yield from merge_sort_recursive(mid, end)
            yield from merge(start, mid, end)

    def merge(start, mid, end):
        left = data[start:mid]
        right = data[mid:end]
        i = j = 0
        k = start

        while i < len(left) and j < len(right):
            colors = [BASE_COLOR] * len(data)
            colors[k] = ACTIVE_COLOR

            if left[i] <= right[j]:
                data[k] = left[i]
                i += 1
            else:
                data[k] = right[j]
                j += 1

            k += 1
            yield data, colors

    yield from merge_sort_recursive(0, len(data))


def quick_sort_anim(data):
    """
    Gerador do algoritmo Quick Sort com emissão de frames via ``yield``.

    O algoritmo utiliza ``yield from`` para propagar os frames gerados
    durante a partição e as chamadas recursivas. Cada comparação com
    o pivô gera um novo frame da animação.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada. A lista é modificada in-place.

    Yields
    ------
    tuple
        Um par ``(data, colors)``, onde o pivô e o elemento comparado
        são destacados visualmente.
    """

    def quick_sort_recursive(low, high):
        if low < high:
            p = yield from partition(low, high)
            yield from quick_sort_recursive(low, p - 1)
            yield from quick_sort_recursive(p + 1, high)

    def partition(low, high):
        pivot_value = data[high]
        i = low - 1

        for j in range(low, high):
            colors = [BASE_COLOR] * len(data)
            colors[high] = ACTIVE_COLOR  # pivô
            colors[j] = ACTIVE_COLOR

            if data[j] <= pivot_value:
                i += 1
                data[i], data[j] = data[j], data[i]

            yield data, colors

        data[i + 1], data[high] = data[high], data[i + 1]
        yield data, colors
        return i + 1

    yield from quick_sort_recursive(0, len(data) - 1)


def heap_sort_anim(data):
    """
    Gerador do algoritmo Heap Sort instrumentado para animação.

    A função utiliza ``yield`` e ``yield from`` para emitir frames
    durante a construção do heap e durante a extração do maior
    elemento, permitindo visualizar a reorganização da heap.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada. A lista é modificada in-place.

    Yields
    ------
    tuple
        Um par ``(data, colors)``, onde os nós envolvidos na troca
        da heap são destacados.
    """

    def heapify(n, i):
        largest = i
        le = 2 * i + 1
        r = 2 * i + 2

        if le < n and data[le] > data[largest]:
            largest = le
        if r < n and data[r] > data[largest]:
            largest = r

        if largest != i:
            colors = [BASE_COLOR] * len(data)
            colors[i] = colors[largest] = ACTIVE_COLOR

            data[i], data[largest] = data[largest], data[i]
            yield data, colors
            yield from heapify(n, largest)

    n = len(data)

    for i in range(n // 2 - 1, -1, -1):
        yield from heapify(n, i)

    for i in range(n - 1, 0, -1):
        colors = [BASE_COLOR] * len(data)
        colors[0] = colors[i] = ACTIVE_COLOR

        data[0], data[i] = data[i], data[0]
        yield data, colors
        yield from heapify(i, 0)


def counting_sort_anim(data):
    """
    Gerador do algoritmo Counting Sort com emissão de frames via ``yield``.

    Diferente dos algoritmos comparativos, cada ``yield`` ocorre
    durante a reconstrução do array ordenado, produzindo um frame
    para cada escrita no array original.

    Parameters
    ----------
    data : list[int]
        Lista de inteiros não negativos a ser ordenada.

    Yields
    ------
    list
        Estado atual da lista após cada escrita durante a reconstrução.
    """

    if not data:
        return

    if min(data) < 0:
        raise ValueError("counting_sort_anim requer inteiros não negativos.")

    max_val = max(data)
    count = [0] * (max_val + 1)

    for x in data:
        count[x] += 1

    idx = 0
    for value, qty in enumerate(count):
        for _ in range(qty):
            data[idx] = value
            idx += 1
            yield data


def radix_sort_anim(data):
    """
    Gerador do algoritmo Radix Sort instrumentado para animação.

    A função utiliza ``yield`` para emitir um frame a cada escrita
    no array durante o Counting Sort aplicado a cada dígito.
    O uso de ``yield from`` propaga os frames de cada etapa.

    Parameters
    ----------
    data : list[int]
        Lista de inteiros não negativos a ser ordenada.

    Yields
    ------
    list
        Estado atual da lista após cada escrita associada a um dígito.
    """

    if not data:
        return

    if min(data) < 0:
        raise ValueError("radix_sort_anim requer inteiros não negativos.")

    def counting_by_digit(exp):
        n = len(data)
        output = [0] * n
        count = [0] * 10

        for i in range(n):
            digit = (data[i] // exp) % 10
            count[digit] += 1

        for i in range(1, 10):
            count[i] += count[i - 1]

        for i in range(n - 1, -1, -1):
            digit = (data[i] // exp) % 10
            output[count[digit] - 1] = data[i]
            count[digit] -= 1

        for i in range(n):
            data[i] = output[i]
            yield data  # ✅ frame por escrita

    max_val = max(data)
    exp = 1
    while max_val // exp > 0:
        yield from counting_by_digit(exp)
        exp *= 10


def bucket_sort_anim(data):
    """
    Gerador do algoritmo Bucket Sort com geração de frames via ``yield``.

    Após a distribuição e ordenação interna dos buckets, a função
    emite um frame a cada escrita no array original durante a
    reconstrução da lista ordenada.

    Parameters
    ----------
    data : list[int | float]
        Lista de valores a ser ordenada.

    Yields
    ------
    list
        Estado atual da lista após cada inserção proveniente dos buckets.
    """

    if not data:
        return

    n = len(data)
    min_val = min(data)
    max_val = max(data)

    if min_val == max_val:
        return

    buckets = [[] for _ in range(n)]

    for x in data:
        idx = int((x - min_val) / (max_val - min_val) * (n - 1))
        buckets[idx].append(x)

    for b in buckets:
        b.sort()

    k = 0
    for b in buckets:
        for x in b:
            data[k] = x
            k += 1
            yield data
