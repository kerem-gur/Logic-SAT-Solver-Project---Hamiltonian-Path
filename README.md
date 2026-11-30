# SAT Solver - Hamiltonian Path

## Problem description

### Question

Is there a permutation $(v_0,\ldots,v_{n-1})$ of the vertices with $(v_p,v_{p+1})\in E$ for every $0\leq p<n-1$? This path visits each vertex exactly once.

### Simple overview

A Hamiltonian path is an ordering of all `n` vertices on a graph with vertices that are numbered from 0 to `n - 1`, in which every consecutive pair is connected by an edge in the direction of travel, and the path can start and finish anywhere.

For example, the graph `0 → 1 → 2`, as all three of its vertices are visited only once.

### Parametres

A directed graph $G=(V,E)$ with $V=\{0,\ldots,n-1\}$, $n\geq1$, and $E\subseteq V\times V$.

### Decision variables

### Constraints

## CNF encoding
