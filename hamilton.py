def read_graph(filename):
    with open(filename, encoding="utf-8") as file:
        return [list(map(int, line.split())) for line in file if line.strip()]

def main():
    filename = input("Graph file: ").strip()
    graph = read_graph(filename)
    print("Vertices:", len(graph))

if __name__ == "__main__":
    main()
