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


def main():
    filename = input("Graph file: ").strip()
    graph = read_graph(filename)
    print("Vertices:", len(graph))
    print("Edges:", sum(sum(row) for row in graph))

if __name__ == "__main__":
    main()
