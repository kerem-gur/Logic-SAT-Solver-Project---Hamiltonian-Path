# SAT Solver - Hamiltonian Path

## Problem Description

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

## CNF Encoding

### Format of encoding

Encode $(p,v)$ as $k=p\cdot n+v+1$ and decode each positive literal $k$ back into $(p,v)$ with `divmod(k - 1, n)`.

`formula.cnf` starts with `p cnf <variables> <clauses>` and every clause occupies one line ending in `0`. 

A minus sign means negation. For example, for $n=3$, `-1 -6 0` forbids starting with `0 -> 2`.

### Clauses

Rules 1–4 give a permutation and Rule 5 makes each step follow an edge. Together with $M$ missing directed edges between distinct vertices, their conjunction has $2n+2n\binom{n}{2}+(n-1)M$ clauses or $O(n^3)$.

## User Documentation

### Requirements

Python 3.8+ and Glucose 4.2.1. The project includes `glucose-macos` for macOS and `glucose` for Linux.

### Usage

Run one instance at a time from the Instances folder. Each run uses the same `formula.cnf` and `result.txt`.

```
$ python3 hamilton.py
Graph file: Instances/satisfiable.txt
Hamiltonian path: 0 -> 1 -> 2
```

`--print-cnf` prints the DIMACS formula and `--stats` shows Glucose’s progress, conflicts and CPU time. These flags can also be used together.

### Inputs

Give each vertex from `0` to `n-1` one row containing its number that is followed by its outgoing neighbours.

Numbers are separated with whitespace and blank lines are ignored. `2` means no outgoing edges and `2 2` means a self-loop. 

Undirected edges must be listed both ways.

### Outputs

SAT prints one path in visiting order and UNSAT prints `There is no Hamiltonian path.` 

Invalid input gives `Error:`. 

`result.txt` stores the signed assignment or `UNSAT`.

## Instances

File in `Instances/` | Result | Description |

`satisfiable.txt` | SAT | The bidirectional chain $0\leftrightarrow1\leftrightarrow2$. |

`unsatisfiable.txt` | UNSAT | Vertices 1, 2 and 3 are each connected only to vertex 0 and visiting all three would require going through 0 twice.|

### `Large.txt` (satisfiable)

`generateLargeInstances.py` shuffles 62 vertices and connects them in that order. It then adds extra edges while following the original order and still visits every vertex exactly once, so the graph has a Hamiltonian path.
