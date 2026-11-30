from itertools import combinations

def read_graph(filename):
    with open(filename, encoding="utf-8") as file:
        rows = [list(map(int, line.split())) for line in file if line.strip()]

    n = len(rows)

    if n == 0:
        raise ValueError("The graph is empty.")
        
    if sorted(row[0] for row in rows) != list(range(n)):
        raise ValueError(f"List each vertex from 0 to {n - 1} on its own line.")
    
    graph = [[False] * n for i in range(n)]
    for vertex, *neighbours in rows:
        for neighbour in neighbours:
            
            if not 0 <= neighbour < n:
                raise ValueError(f"Vertex {neighbour} is outside of the graph.")
                
            graph[vertex][neighbour] = True
            
    return graph

def variable(position, vertex, n):
    return position * n + vertex + 1


def exactly_one(choices, clauses):
    
    clauses.append(choices)
    for a, b in combinations(choices, 2):
        clauses.append([-a, -b])


def encode(graph):
    
    n = len(graph)
    clauses = []

    #each position has one vertex and vice versa
    for position in range(n):
        exactly_one([variable(position, v, n) for v in range(n)], clauses)
    for v in range(n):
        exactly_one([variable(position, v, n) for position in range(n)], clauses)

    #A missing edge rules out that step in the path
    for position in range(n - 1):
        for u in range(n):
            for v in range(n):
                if u != v and not graph[u][v]:
                    clauses.append([-variable(position, u, n), -variable(position + 1, v, n)])
        
    return clauses


def main():
    filename = input("Graph file: ").strip()
    graph = read_graph(filename)

    for clause in encode(graph):
        print(*clause)

if __name__ == "__main__":
    main()
