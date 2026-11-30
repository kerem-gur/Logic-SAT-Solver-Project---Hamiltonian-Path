import random

def generate_graph(n, seed):

    if n < 1:
        raise ValueError("Use at least one vertex.")

    rng = random.Random(seed)
    path = list(range(n))
    rng.shuffle(path)
    neighbours = [set() for _ in range(n)]

    
    #Connects adjacent vertices in the shuffled order
    for u, v in zip(path, path[1:]):
        neighbours[u].add(v)
        neighbours[v].add(u)

    # Collects pairs that are available as extra edges
    unused = []
    for u in range(n):
        for v in range(u + 1, n):

            if v not in neighbours[u]:
                unused.append((u, v))

    extra = min(n // 2, len(unused))

    for u, v in rng.sample(unused, extra):
        neighbours[u].add(v)
        neighbours[v].add(u)

    return neighbours

if __name__ == "__main__":

    graph = generate_graph(62, seed=11)
    
    for vertex, neighbours in enumerate(graph):
        print(vertex, *sorted(neighbours))