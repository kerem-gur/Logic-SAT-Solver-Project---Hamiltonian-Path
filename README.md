# SAT Solver - Hamiltonian Path

## Problem description

### Question

Is there a permutation $(v_0,\ldots,v_{n-1})$ of the vertices with $(v_p,v_{p+1})\in E$ for every $0\leq p<n-1$ that visits every vertex exactly once? 

### Simple overview

A Hamiltonian path is an ordering of all `n` vertices on a graph with vertices that are numbered from 0 to `n - 1`, in which every consecutive pair is connected by an edge in the direction of travel, and the path can start and finish anywhere.

For example, the graph `0 → 1 → 2`, as all three of its vertices are visited only once.

### Parametres

A directed graph $G=(V,E)$ with $V=\{0,\ldots,n-1\}$, $n\geq1$, and $E\subseteq V\times V$.

### Decision variables

$x_{p,v}$ is true when vertex $v$ occupies position $p$. There are $n^2$ variables with $0\leq p,v<n$.

### Constraints

1. $\bigvee_{v\in V}x_{p,v}$ fills each position $p$.
2. $\neg x_{p,u}\lor\neg x_{p,v}$ prevents two vertices $u<v$ from sharing position $p$.
3. $\neg x_{p,v}\lor\neg x_{q,v}$ prevents vertex $v$ from occupying two positions $p<q$.
4. $\bigvee_{p=0}^{n-1}x_{p,v}$ requires every vertex $v$ to appear.
5. For $0\leq p<n-1$, if $u\ne v$ and $(u,v)\notin E$, add $\neg x_{p,u}\lor\neg x_{p+1,v}$.

## CNF encoding
