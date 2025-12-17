# 📚 Sorting Algorithms — Benchmark & Visualization

Este projeto apresenta uma análise comparativa de algoritmos de ordenação, combinando:
- Benchmark de desempenho (tempo de execução)
- Visualizações animadas em GIF para fins didáticos
- Separação clara entre medição e visualização, evitando vieses

O objetivo é demonstrar diferenças de complexidade, comportamento e estratégia entre algoritmos clássicos de ordenação.

---

## 🧠 Algoritmos Implementados

### 🔹 Algoritmos por comparação

#### 🔁 Bubble Sort

**Como funciona**: 
- Percorre a lista várias vezes
- Compara pares adjacentes
- Troca se estiverem fora de ordem
- O maior valor “borbulha” para o final a cada iteração

**Complexidade**:
- Tempo: 𝑂(𝑛²)
- Espaço: 𝑂(1)

**Aplicação recomendada**:
- Didático
- Listas muito pequenas
- Quando simplicidade é mais importante que desempenho

#### 🎯 Selection Sort
**Como funciona**:
- Procura o menor elemento
- Coloca na primeira posição
- Repete para o restante da lista

**Complexidade**:
- Tempo: 𝑂(𝑛²)
- Espaço: 𝑂(1)

**Aplicação recomendada**:
- Ambientes com pouca memória
- Quando o número de trocas precisa ser mínimo

#### ✍️ Insertion Sort
**Como funciona**:
- Constrói a lista ordenada aos poucos
- Insere cada elemento na posição correta

**Complexidade**:
- Melhor caso: 𝑂(𝑛)
- Pior caso: 𝑂(𝑛²)

**Aplicação recomendada**:
- Listas quase ordenadas
- Pequenos conjuntos de dados
- Muito usado internamente em algoritmos híbridos

#### 🧩 Merge Sort
**Como funciona**:
- Divide a lista em partes menores
- Ordena recursivamente
- Junta tudo de forma ordenada

**Complexidade**:
- Tempo: 𝑂(𝑛 log⁡ 𝑛)
- Espaço: 𝑂(𝑛)

**Aplicação recomendada**:
- Grandes volumes de dados
- Quando estabilidade é importante
- Processamento externo (arquivos grandes)

#### ⚡ Quick Sort
**Como funciona**:
- Escolhe um pivô
- Divide a lista em menores e maiores que o pivô
- Ordena recursivamente

**Complexidade**:
- Médio: 𝑂(𝑛 log ⁡𝑛)
- Pior caso: 𝑂(𝑛²)

**Aplicação recomendada**:
- Uso geral
- Muito rápido na prática
- Base do `sort()` do Python (com otimizações)

#### 🏗️ Heap Sort
**Como funciona**:
- Constrói uma heap (árvore binária)
- Remove o maior elemento repetidamente

**Complexidade**:
- Tempo: 𝑂(𝑛 log ⁡𝑛)
- Espaço: 𝑂(1)

**Aplicação recomendada**:
- Quando memória extra não é permitida
- Sistemas embarcados
- Ordenação garantida sem pior caso ruim

#### 🔢 Counting Sort
**Como funciona**:
- Conta quantas vezes cada valor aparece
- Reconstrói a lista ordenada

**Complexidade**:
- Tempo: 𝑂(𝑛+𝑘)
- Espaço: 𝑂(𝑘)

**Aplicação recomendada**:
- Valores inteiros pequenos
- Dados com intervalo conhecido
- Extremamente rápido nesses casos

#### 🐚 Shell Sort
- Como funciona
- Versão otimizada do Insertion Sort
- Compara elementos distantes
- Reduz o intervalo progressivamente

**Complexidade**:
- Médio: 𝑂(𝑛<sup>1.5</sup>)

**Aplicação recomendada**:
- Alternativa simples ao Quick Sort
- Quando recursão não é desejável

---

### 🔹 Algoritmos não comparativos

#### 🔠 Radix Sort
**Como funciona**:
- Ordena dígito por dígito
- Usa outro algoritmo estável internamente

**Complexidade**:
- Tempo: 𝑂(𝑛⋅𝑘)

**Aplicação recomendada**:
- Números grandes
- Strings
- CPFs, IDs, códigos

#### 🪣 Bucket Sort
**Como funciona**:
- Divide os dados em “baldes”
- Ordena cada balde
- Junta tudo

**Complexidade**:
- Médio: 𝑂(𝑛)
- Pior caso: 𝑂(𝑛²)

**Aplicação recomendada**:
- Dados uniformemente distribuídos
- Valores reais
- Estatística e simulações

#### 🪮 Comb Sort
- Como funciona
- Evolução do Bubble Sort
- Usa um “gap” maior no início
- Reduz o gap até chegar a 1

**Complexidade**:
- Médio: 𝑂(𝑛 log ⁡𝑛)

**Aplicação recomendada**:
- Melhor que Bubble Sort
- Visualmente excelente para animações
- Didático e eficiente para listas médias

---

## ⏱️ Benchmark de Desempenho

Os benchmarks são executados com datasets de tamanhos variados, respeitando as características de cada algoritmo:

- Algoritmos quadráticos usam datasets menores

- Algoritmos eficientes usam datasets maiores

- Algoritmos lineares usam datasets compatíveis com suas restrições

📌 Importante: O código de benchmark é totalmente separado do código de visualização. As animações não são usadas para medir desempenho.

Os resultados são exportados para um arquivo CSV (resultados_sort.csv) para análise posterior.

---

## 🎞️ Visualizações Animadas
Cada algoritmo possui uma animação em GIF que ilustra seu funcionamento interno.

**Características das animações**
- Barras verticais representando os valores do array
- Destaque visual dos elementos ativos em cada passo
- Fundo neutro e sem eixos para reduzir distrações
- Dimensão wide

**Destaque visual**

- 🔵 Azul: elementos inativos

- 🟠 Laranja: elementos sendo comparados, movidos ou escritos

O tipo de destaque varia conforme o algoritmo:

- Comparações adjacentes (Bubble, Comb)
- Seleção de mínimo (Selection)
- Inserção progressiva (Insertion)
- Pivô e partições (Quick)
- Escritas durante merge ou reconstrução (Merge, Counting, Radix, Bucket)

---

## ⏲️ Normalização de Duração
Todas as animações são normalizadas para aproximadamente 12 segundos.

**Como isso funciona**:

- O algoritmo animado é executado uma vez para contar o número de frames
- O intervalo entre frames é calculado automaticamente
- Limites mínimos e máximos de intervalo são respeitados para evitar:
  - animações rápidas demais
  - sobrecarga de renderização

📌 Devido a diferenças naturais entre algoritmos, a duração pode variar levemente, mas permanece próxima de 8 segundos.

---

## ⚠️ Observações Técnicas Importantes

- Visualização não é benchmark
- Datasets usados nas animações são menores, focados em clareza visual
- Algoritmos como Radix e Counting exigem granularidade adicional para animação
- O uso de generators (yield) permite animações eficientes e controladas
- O cache de frames é desativado para evitar uso excessivo de memória

## 📁 Estrutura do Projeto

```plaintext
├─ data                        # Armazenar resultados e gifs
|
├─ src/
|   ├─ datasets.py             # Geração de datasets
|   ├─ sorts.py                # Implementações para benchmark
|   ├─ animation.py            # Animações
|   ├─ func_sort_animations.py # Funções específicas para animação
|   └─ measure_time.py         # Funções para calcular tempo de execução
|
└─ main.py                     # Função principal
 ```

## Animações dos Métodos

### Bubble Sort
![bubble](data/bubble_sort.gif)

### Selection Sort
![selection](data/selection_sort.gif)

### Insertion Sort
![insertion](data/insertion_sort.gif)

### Shell Sort
![shell](data/shell_sort.gif)

### Comb Sort
![comb](data/comb_sort.gif)

### Quick Sort
![quick](data/quick_sort.gif)

### Heap Sort
![heap](data/heap_sort.gif)

### Counting Sort
![counting](data/counting_sort.gif)

### Bucket Sort
![bucket](data/bucket_sort.gif)