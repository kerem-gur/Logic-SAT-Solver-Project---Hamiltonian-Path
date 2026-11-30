import argparse
from itertools import combinations
import subprocess
import sys
import os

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


def write_formula(graph, formula):
    clauses = encode(graph)
    with open(formula, "w", encoding="ascii") as file:
        print("p cnf", len(graph) ** 2, len(clauses), file=file)
        
        for clause in clauses:
            print(*clause, 0, file=file)

def read_path(result, graph):
    n = len(graph)
    path = [-1] * n
    with open(result, encoding="ascii") as file:
        literals = file.read().split()

    
    for literal in map(int, literals):
        if literal > 0:
            position, vertex = divmod(literal - 1, n)
            
            if position >= n or path[position] != -1:
                raise ValueError("Glucose returned an invalid assignment.")
                
            path[position] = vertex

    if sorted(path) != list(range(n)) or any(not graph[u][v] for u, v in zip(path, path[1:])):
        raise ValueError("The assignment does not give a Hamiltonian path.")

    return path

def solve(graph, print_cnf, stats):
    glucose = "./glucose-macos" if sys.platform == "darwin" else "./glucose"
    formula = "formula.cnf"
    result = "result.txt"
    clear_result(result)
    write_formula(graph, formula)

    if print_cnf:
        with open(formula, encoding="ascii") as file:
            print(file.read(), end="", flush=True)

    run = subprocess.run([glucose, formula, result], stdout=None if stats else subprocess.DEVNULL)
    
    if run.returncode == 20:
        return None
        
    if run.returncode != 10:
        clear_result(result)
        raise ValueError(f"Glucose stopped with exit code {run.returncode}.")
        
    return read_path(result, graph)

def clear_result(result):
    try:
        os.remove(result)
    except FileNotFoundError:
        pass

def main():
    parser = argparse.ArgumentParser(description="Find a Hamiltonian path using Glucose.")
    parser.add_argument("--print-cnf", action="store_true", help="print the generated formula")
    parser.add_argument("--stats", action="store_true", help="show Glucose statistics")
    args = parser.parse_args()
    
    try:
        filename = input("Graph file: ").strip()
        graph = read_graph(filename)
        path = solve(graph, args.print_cnf, args.stats)
    except (OSError, ValueError, EOFError) as error:
        parser.exit(1, f"Error: {error}\n")

    if path == None:
        print("There is no Hamiltonian path.")
    else:
        print("Hamiltonian path:", " -> ".join(map(str, path)))

if __name__ == "__main__":
    main()
