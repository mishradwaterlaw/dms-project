# Transport Networks in Graph Theory Mysuru to Hubballi

A lightweight, single-script Python prototype for our **Discrete Mathematics (DMS)** mini project on **Transport Networks in Graph Theory**.

It models an 8-city Karnataka highway corridor from **Mysuru (Source)** to **Hubballi (Sink)** as a simple, directed, weighted graph, solves the **Maximum Flow** and **Minimum Cut** optimization problem, programmatically verifies the **Max-Flow Min-Cut Theorem**, finds the **shortest Hamiltonian path (mini-TSP)** across all cities, and visualizes the network and its bottlenecks using Matplotlib.

![Mysuru to Hubballi Transport Network](network.png)

---

## Why We Chose This Project

1. **Direct Syllabus Alignment**  
   This project maps directly to the *Graph Theory and Applications* unit and its self-learning topics:
   - **Types of Graphs**: classifies our network as a *simple, directed, weighted graph* (contrasted against undirected graphs, multigraphs, and pseudographs).
   - **Transport Networks & Optimization**: solves a realistic freight-capacity problem using the **Max-Flow Min-Cut Theorem** and the **Edmonds-Karp algorithm**.
   - **Hamiltonian Paths & Travelling Salesman Problem (TSP)**: demonstrates finding routes that visit every city exactly once and selecting the minimum-distance route.
2. **Real-World Relevance (Mysuru → Hubballi Corridor)**  
   Instead of abstract vertex labels (`A, B, C...`), we modeled actual Karnataka cities (`Mysuru`, `Mandya`, `Bengaluru`, `Hassan`, `Tumakuru`, `Shivamogga`, `Chitradurga`, `Hubballi`) with approximate road distances (km) and realistic highway capacities (trucks/hour).
3. **Non-Trivial Middle Bottleneck**  
   The capacities are deliberately designed so that the bottleneck is *not* trivially at the source or sink, but in the middle of the network—making the Min-Cut partition visually and mathematically meaningful.
4. **Simple, Self-Contained, Demo-Ready**  
   Everything lives in a single readable script (`transport_network.py`, ~155 lines) using only `networkx` and `matplotlib`—no web servers, databases, or heavy frameworks—so any teammate can understand, modify, and present it in minutes.

---

## What the Project Does

Running `transport_network.py` performs six steps in order:

1. **Graph Basics**: Prints node count, edge count, graph classification (simple, directed, weighted), and source/sink cities.
2. **Maximum Flow (Edmonds-Karp)**: Computes the maximum number of trucks/hour that can travel from Mysuru to Hubballi and prints a table of flow, capacity, and saturation status (`SATURATED` vs. `Available`) for every route.
3. **Minimum Cut (Bottleneck Detection)**: Partitions the vertices into set **S** (source side) and set **T** (sink side), lists the exact bottleneck edges crossing from `S` to `T`, and computes the total cut capacity.
4. **Max-Flow Min-Cut Theorem Verification**: Executes an actual `assert max_flow == cut_value` check and prints confirmation that the theorem holds.
5. **Hamiltonian Path & Shortest Route (TSP Bonus)**: Runs a brute-force permutation search (`itertools.permutations`) to find all Hamiltonian paths starting at `Mysuru` and ending at `Hubballi` (falling back to the undirected graph if none exist in the directed graph), and reports the shortest route by total distance in km.
6. **Interactive Visualization**: Opens a Matplotlib figure (and saves `network.png`) with a fixed, zero-crossing left-to-right layout highlighting the source, sink, edge `flow/capacity` labels, and thick red bottleneck edges.

---

## Network Model

- **Source (`s`)**: `Mysuru`
- **Sink (`t`)**: `Hubballi`
- **Vertices (`|V| = 8`)**: `Mysuru`, `Mandya`, `Bengaluru`, `Hassan`, `Tumakuru`, `Shivamogga`, `Chitradurga`, `Hubballi`
- **Directed Edges (`|E| = 13`)**:

| From | To | Capacity (trucks/hr) | Distance (km) | In Min Cut? |
| :--- | :--- | :---: | :---: | :---: |
| Mysuru | Mandya | 30 | 45 | No |
| Mysuru | Hassan | 25 | 115 | No |
| Mandya | Bengaluru | 28 | 100 | No |
| Hassan | Mandya | 10 | 110 | No |
| Bengaluru | Hassan | 12 | 185 | No |
| Bengaluru | Tumakuru | 25 | 70 | No |
| Hassan | Tumakuru | 15 | 140 | No |
| **Hassan** | **Shivamogga** | **10** | **175** | **Yes (Bottleneck)** |
| **Tumakuru** | **Shivamogga** | **6** | **210** | **Yes (Bottleneck)** |
| **Tumakuru** | **Chitradurga** | **12** | **130** | **Yes (Bottleneck)** |
| Shivamogga | Chitradurga | 10 | 115 | No |
| Shivamogga | Hubballi | 20 | 215 | No |
| Chitradurga | Hubballi | 22 | 205 | No |

---

## Setup (For Teammates)

### Prerequisites
- **Python 3.8 or higher** (check with `python --version` or `python3 --version`)
- **Git** (to clone the repository)

### 1. Clone the Repository
```bash
git clone https://github.com/mishradwaterlaw/dms-project.git
cd dms-project
```

### 2. (Optional, Recommended) Create a Virtual Environment
- **Windows (PowerShell)**:
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
- **macOS / Linux**:
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### 3. Install Dependencies
This project only requires `networkx` and `matplotlib`:
```bash
pip install networkx matplotlib
```

---

## How to Run

From inside the `dms-project` folder:

- **Windows**:
  ```powershell
  python transport_network.py
  ```
- **macOS / Linux**:
  ```bash
  python3 transport_network.py
  ```

---

## What to Expect

### 1. Terminal Output
Running the script prints five clearly separated sections in your terminal:

```text
=== 1. GRAPH BASICS ===
Nodes (cities) : 8 -> Mysuru, Mandya, Hassan, Bengaluru, Tumakuru, Shivamogga, Chitradurga, Hubballi
Edges (routes) : 13
Graph type     : Simple, Directed, Weighted Graph (no self-loops or parallel edges)
Source -> Sink : Mysuru -> Hubballi

=== 2. MAXIMUM FLOW (EDMONDS-KARP) ===
Maximum Flow from Mysuru to Hubballi: 28 trucks/hr

Route                          Flow   Capacity       Status
------------------------------------------------------------
Mysuru -> Mandya                  3         30    Available
Mysuru -> Hassan                 25         25    SATURATED
Mandya -> Bengaluru               3         28    Available
Hassan -> Mandya                  0         10    Available
Hassan -> Tumakuru               15         15    SATURATED
Hassan -> Shivamogga             10         10    SATURATED
Bengaluru -> Hassan               0         12    Available
Bengaluru -> Tumakuru             3         25    Available
Tumakuru -> Shivamogga            6          6    SATURATED
Tumakuru -> Chitradurga          12         12    SATURATED
Shivamogga -> Chitradurga         0         10    Available
Shivamogga -> Hubballi           16         20    Available
Chitradurga -> Hubballi          12         22    Available

=== 3. MINIMUM CUT (BOTTLENECK) ===
S side (contains Source): ['Bengaluru', 'Hassan', 'Mandya', 'Mysuru', 'Tumakuru']
T side (contains Sink)  : ['Chitradurga', 'Hubballi', 'Shivamogga']
Bottleneck edges (S -> T):
  - Hassan -> Shivamogga (capacity = 10 trucks/hr)
  - Tumakuru -> Shivamogga (capacity = 6 trucks/hr)
  - Tumakuru -> Chitradurga (capacity = 12 trucks/hr)
Total Min-Cut Capacity  : 28 trucks/hr

=== 4. THEOREM VERIFICATION ===
Max flow (28) == Min cut capacity (28): Max-Flow Min-Cut Theorem verified

=== 5. HAMILTONIAN PATH & SHORTEST ROUTE (TSP BONUS) ===
Found 2 Hamiltonian path(s) in the directed graph (Mysuru -> Hubballi):
  - Mysuru -> Hassan -> Mandya -> Bengaluru -> Tumakuru -> Shivamogga -> Chitradurga -> Hubballi  (925 km)
  - Mysuru -> Mandya -> Bengaluru -> Hassan -> Tumakuru -> Shivamogga -> Chitradurga -> Hubballi  (1000 km)
Shortest Hamiltonian route (TSP): Mysuru -> Hassan -> Mandya -> Bengaluru -> Tumakuru -> Shivamogga -> Chitradurga -> Hubballi (925 km)
```

### 2. Graph Window (`network.png`)
Immediately after printing the output, a Matplotlib window opens (and saves an updated `network.png` in the same folder):
- **Green node**: Source (`Mysuru`)
- **Orange node**: Sink (`Hubballi`)
- **Light blue nodes**: Intermediate cities
- **Thick red arrows**: The 3 min-cut bottleneck routes (`12/12`, `6/6`, `10/10`)
- **Gray arrows**: All other routes
- **Edge labels (`flow/capacity`)**: Show actual trucks/hour carried versus total road capacity
- **Title**: `Max flow = Min cut = 28 trucks/hr`

Close the Matplotlib window to end the program cleanly.

---

## Hand-Verification of the Result

Tracing augmenting paths from `Mysuru` to `Hubballi`:
1. `Mysuru → Hassan → Shivamogga → Hubballi`: pushes **10** (saturates `Hassan → Shivamogga`)
2. `Mysuru → Hassan → Tumakuru → Chitradurga → Hubballi`: pushes **12** (saturates `Tumakuru → Chitradurga`)
3. `Mysuru → Hassan → Tumakuru → Shivamogga → Hubballi`: pushes **3** (saturates `Mysuru → Hassan` & `Hassan → Tumakuru`)
4. `Mysuru → Mandya → Bengaluru → Tumakuru → Shivamogga → Hubballi`: pushes **3** (saturates `Tumakuru → Shivamogga`)

- **Total Flow** = `10 + 12 + 3 + 3 = 28 trucks/hr`
- **Minimum Cut (`S → T`)** = `Hassan → Shivamogga (10)` + `Tumakuru → Shivamogga (6)` + `Tumakuru → Chitradurga (12)` = **`28 trucks/hr`**

---

## Live Demo Experiments

All routes are listed in `ROUTES` at the top of `transport_network.py` so you can modify capacities live during a presentation:

- **Upgrade a bottleneck edge** — Change `("Tumakuru", "Chitradurga", 12, 130)` from `12` to `20`:
  - Max flow and min cut immediately rise from **28 → 36 trucks/hr** (`10 + 6 + 20 = 36`).
- **Upgrade a non-bottleneck edge** — Change `("Mysuru", "Mandya", 30, 45)` from `30` to `50`:
  - Max flow stays at **28 trucks/hr**, demonstrating that expanding non-bottleneck routes cannot increase total network throughput.

---

## Algorithms & Complexity

| Problem | Algorithm Used | Time Complexity |
| :--- | :--- | :--- |
| Maximum Flow | Edmonds-Karp (BFS augmenting paths) | `O(V · E²)` |
| Minimum Cut | Residual reachability from `s` after max flow | `O(V · E²)` |
| Hamiltonian Path / Mini-TSP | Brute-force over `(V - 2)!` permutations | `O((V - 2)! · V)` (`6! = 720` checks here) |

---

## Project Structure

```text
dms-project/
├── transport_network.py   # Complete project script (graph, max-flow, min-cut, Hamiltonian/TSP, plot)
├── network.png            # Generated graph visualization with red min-cut bottleneck edges
├── README.md              # Project documentation, setup, and demo guide
├── docs/
│   └── presenting pointsscript .md  # Presentation script (Zash & Ujwal), output snapshots, and line-by-line code guide
└── .gitignore             # Ignores Python cache and virtual environments
```
