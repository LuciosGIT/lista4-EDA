import heapq

def uniform_cost_search(grafo, inicio, objetivo):
    fronteira = [(0, inicio, [inicio])]
    visitado = {}

    while fronteira:
        custo, atual, caminho = heapq.heappop(fronteira)

        if atual in visitado and visitado[atual] <= custo:
            continue
        
        visitado[atual] = custo
        if atual == objetivo:
            return custo, caminho

        for vizinho, peso in grafo[atual]:
            novo_custo = custo + peso
            heapq.heappush(fronteira, (novo_custo, vizinho, caminho + [vizinho]))

    return None, None


# Exemplo
grafo = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 6)],
    'E': [('G', 1)],
    'F': [('G', 2)],
    'G': []
}

custo, caminho = uniform_cost_search(grafo, 'A', 'G')
print("Custo mínimo:", custo)
print("Caminho:", caminho)
