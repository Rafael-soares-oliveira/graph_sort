def bubble_sort(data):
    """
    Ordena a lista usando Bubble Sort (in-place).

    Parameters
    ----------
    data (list):
        lista de elementos comparáveis

    Returns
    ----------
    None (a lista é modificada diretamente)
    """
    n = len(data)

    for i in range(n):
        change = False

        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                change = True

        if not change:
            break


def selection_sort(data):
    """
    Ordena a lista usando Selection Sort (in-place).

    Parameters
    ----------
    data (list):
        lista de elementos comparáveis

    Returns
    ----------
    None (a lista é modificada diretamente)
    """
    n = len(data)

    for i in range(n):
        indice_min = i

        for j in range(i + 1, n):
            if data[j] < data[indice_min]:
                indice_min = j

        if indice_min != i:
            data[i], data[indice_min] = data[indice_min], data[i]


def insertion_sort(data):
    """
    Ordena a lista usando Insertion Sort (in-place).
    """
    for i in range(1, len(data)):
        atual = data[i]
        j = i - 1

        while j >= 0 and data[j] > atual:
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = atual


def merge_sort(data):
    """
    Ordena a lista usando Merge Sort (in-place).
    """
    if len(data) > 1:
        meio = len(data) // 2
        esquerda = data[:meio]
        direita = data[meio:]

        merge_sort(esquerda)
        merge_sort(direita)

        i = j = k = 0

        while i < len(esquerda) and j < len(direita):
            if esquerda[i] <= direita[j]:
                data[k] = esquerda[i]
                i += 1
            else:
                data[k] = direita[j]
                j += 1
            k += 1

        while i < len(esquerda):
            data[k] = esquerda[i]
            i += 1
            k += 1

        while j < len(direita):
            data[k] = direita[j]
            j += 1
            k += 1


def quick_sort(data):
    """
    Ordena a lista usando Quick Sort (in-place).
    """

    def _quick_sort(lista, inicio, fim):
        if inicio < fim:
            pivo = particionar(lista, inicio, fim)
            _quick_sort(lista, inicio, pivo - 1)
            _quick_sort(lista, pivo + 1, fim)

    def particionar(lista, inicio, fim):
        pivo = lista[fim]
        i = inicio - 1

        for j in range(inicio, fim):
            if lista[j] <= pivo:
                i += 1
                lista[i], lista[j] = lista[j], lista[i]

        lista[i + 1], lista[fim] = lista[fim], lista[i + 1]
        return i + 1

    _quick_sort(data, 0, len(data) - 1)


def heap_sort(data):
    """
    Ordena a lista usando Heap Sort (in-place).
    """

    def heapify(n, i):
        maior = i
        esq = 2 * i + 1
        dir = 2 * i + 2

        if esq < n and data[esq] > data[maior]:
            maior = esq

        if dir < n and data[dir] > data[maior]:
            maior = dir

        if maior != i:
            data[i], data[maior] = data[maior], data[i]
            heapify(n, maior)

    n = len(data)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n - 1, 0, -1):
        data[0], data[i] = data[i], data[0]
        heapify(i, 0)


def shell_sort(data):
    """
    Ordena a lista usando Shell Sort (in-place).
    """
    n = len(data)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = data[i]
            j = i

            while j >= gap and data[j - gap] > temp:
                data[j] = data[j - gap]
                j -= gap

            data[j] = temp

        gap //= 2


def comb_sort(data):
    """
    Ordena a lista usando Comb Sort (in-place).
    """
    n = len(data)
    gap = n
    shrink = 1.3
    ordenado = False

    while not ordenado:
        gap = int(gap / shrink)
        if gap <= 1:
            gap = 1
            ordenado = True

        i = 0
        while i + gap < n:
            if data[i] > data[i + gap]:
                data[i], data[i + gap] = data[i + gap], data[i]
                ordenado = False
            i += 1


def counting_sort(data):
    """
    Ordena a lista usando Counting Sort.
    Requisitos:
        - Apenas inteiros
        - Valores >= 0
    """
    if not data:
        return

    max_val = max(data)
    count = [0] * (max_val + 1)

    for num in data:
        count[num] += 1

    idx = 0
    for valor, qtd in enumerate(count):
        for _ in range(qtd):
            data[idx] = valor
            idx += 1


def radix_sort(data):
    """
    Ordena a lista usando Radix Sort.
    Requisitos:
        - Apenas inteiros
        - Valores >= 0
    """

    def counting_sort_por_digito(exp):
        n = len(data)
        output = [0] * n
        count = [0] * 10

        for i in range(n):
            index = data[i] // exp
            count[index % 10] += 1

        for i in range(1, 10):
            count[i] += count[i - 1]

        i = n - 1
        while i >= 0:
            index = data[i] // exp
            output[count[index % 10] - 1] = data[i]
            count[index % 10] -= 1
            i -= 1

        for i in range(n):
            data[i] = output[i]

    if not data:
        return

    max_val = max(data)
    exp = 1

    while max_val // exp > 0:
        counting_sort_por_digito(exp)
        exp *= 10


def bucket_sort(data):
    """
    Ordena a lista usando Bucket Sort.
    Requisitos:
        - Números (int ou float)
        - Distribuição razoavelmente uniforme
    """
    if not data:
        return

    n = len(data)
    min_val = min(data)
    max_val = max(data)

    # evita divisão por zero
    if min_val == max_val:
        return

    buckets = [[] for _ in range(n)]

    for num in data:
        index = int((num - min_val) / (max_val - min_val) * (n - 1))
        buckets[index].append(num)

    idx = 0
    for bucket in buckets:
        bucket.sort()  # insertion sort implícito do Python
        for num in bucket:
            data[idx] = num
            idx += 1
