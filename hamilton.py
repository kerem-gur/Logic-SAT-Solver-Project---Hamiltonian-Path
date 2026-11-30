def read_graph(filename):
    with open(filename, encoding="utf-8") as file:
        return [list(map(int, line.split())) for line in file if line.strip()]

    n = len(rows)
    graph = [[False] * n for i in range(n)]
    for vertex, *neighbours in rows:
        for neighbour in neighbours:
            graph[vertex][neighbour] = True
    return graph


def main():
    filename = input("Graph file: ").strip()
    graph = read_graph(filename)
    print("Vertices:", len(graph))
    print("Edges:", sum(sum(row) for row in graph))

if __name__ == "__main__":
    main()
