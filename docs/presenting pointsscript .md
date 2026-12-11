# Presentation Script & Line-by-Line Code Guide

**Project**: Transport Networks in Graph Theory — Mysuru to Hubballi Road Network  
**Presenters**: **Zash** (Intro, Section 1, Section 2) & **Ujwal** (Section 3, Section 4, Section 5, Graph & Closing)  
**Target Duration**: ~2–3 minutes (or condensed 1-minute express demo)

---

## Quick Role Split & Timing

| Part | Speaker | Focus | Code Reference | Approx. Time |
| :--- | :--- | :--- | :--- | :---: |
| **Intro** | **Zash** | Topic, real-world model, syllabus tie-in | `Lines 1–39` | 20 sec |
| **Section 1** | **Zash** | Graph basics & types of graphs | `Lines 42–47`, `94–102` | 20 sec |
| **Section 2** | **Zash** | Maximum Flow (Edmonds-Karp) & flow table | `Lines 104–116` | 30 sec |
| **Section 3** | **Ujwal** | Minimum Cut (`S`/`T` sets & bottleneck edges) | `Lines 118–127` | 25 sec |
| **Section 4** | **Ujwal** | Max-Flow Min-Cut Theorem verification (`assert`) | `Lines 129–132` | 15 sec |
| **Section 5** | **Ujwal** | Hamiltonian Path & Shortest Route (TSP bonus) | `Lines 50–59`, `134–148` | 25 sec |
| **Visual & Closing** | **Ujwal** | Matplotlib graph (`network.png`) & live-edit takeaway | `Lines 62–91`, `150–155` | 25 sec |

> **Pre-Demo Tip**: Open the terminal in the `dms` folder and have `transport_network.py` open side-by-side. Right before Zash finishes the Intro, run:
> ```powershell
> python transport_network.py
> ```

---

## Part 1 — Zash's Script (Intro + Section 1 + Section 2)

### Intro — Topic & Motivation
*(Before or right as you run `python transport_network.py`)*

> "Good morning/afternoon ma'am/sir. Today, Ujwal and I are presenting our Discrete Mathematics mini project on **Transport Networks in Graph Theory**."
>
> "In graph theory, a transport network is a **directed, weighted graph** where goods move from a **source** to a **sink**, and every directed edge has a maximum **capacity**. To make this practical rather than abstract, we modeled an 8-city Karnataka highway network carrying freight trucks from **Mysuru** (our source) to **Hubballi** (our sink)."
>
> "The entire prototype is a single clean Python script using only **NetworkX** for graph algorithms and **Matplotlib** for visualization. Each highway stores two weights: **capacity** in trucks per hour for max flow, and **distance** in kilometers for our Hamiltonian path / TSP bonus."

---

### Section 1 — Graph Basics & Types of Graphs
*(Point to `=== 1. GRAPH BASICS ===` in the terminal)*

**Output Snapshot (Section 1):**
```text
=== 1. GRAPH BASICS ===
Nodes (cities) : 8 -> Mysuru, Mandya, Hassan, Bengaluru, Tumakuru, Shivamogga, Chitradurga, Hubballi
Edges (routes) : 13
Graph type     : Simple, Directed, Weighted Graph (no self-loops or parallel edges)
Source -> Sink : Mysuru -> Hubballi
```

> "Starting with **Section 1 — Graph Basics**, our program builds the road network and prints its structure:
> - **8 nodes** representing cities: Mysuru, Mandya, Hassan, Bengaluru, Tumakuru, Shivamogga, Chitradurga, and Hubballi.
> - **13 directed edges** representing one-way freight corridors.
> - Connecting directly to **Types of Graphs** from our syllabus, this is a **simple, directed, weighted graph**—*simple* because there are no self-loops or parallel edges (unlike multigraphs or pseudographs), *directed* because flow moves in a defined direction, and *weighted* because every edge carries capacity and distance."

**Key points to remember if asked:**
- Source = `Mysuru`, Sink = `Hubballi`.
- Intermediate cities obey **flow conservation** (trucks entering = trucks leaving).

---

### Section 2 — Maximum Flow (Edmonds-Karp)
*(Point to `=== 2. MAXIMUM FLOW (EDMONDS-KARP) ===` and the flow table in the terminal)*

**Output Snapshot (Section 2):**
```text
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
```

> "Next, in **Section 2**, we answer the core optimization question: *What is the maximum number of trucks per hour that can travel from Mysuru to Hubballi simultaneously without overloading any highway?*"
>
> "We compute this using the **Edmonds-Karp algorithm**, which is the Breadth-First Search (BFS) implementation of Ford-Fulkerson. In every step, BFS finds the shortest augmenting path with remaining capacity in the residual graph, giving a guaranteed polynomial time complexity of **O(V · E²)**."
>
> "As the output shows, our **Maximum Flow is 28 trucks per hour**. Below that, the table prints every route's assigned flow versus its capacity, marking full highways as **SATURATED**—like `Mysuru -> Hassan (25/25)` and `Tumakuru -> Chitradurga (12/12)`—while routes like `Mysuru -> Mandya (3/30)` still have spare capacity."

**Handoff to Ujwal:**
> "Now Ujwal will explain *why* the network tops out at 28 trucks per hour using the Minimum Cut, verify the theorem, show our Hamiltonian TSP bonus, and walk through the graph visualization."

---

## Part 2 — Ujwal's Script (Section 3 + Section 4 + Section 5 + Graph)

### Section 3 — Minimum Cut (Bottleneck)
*(Point to `=== 3. MINIMUM CUT (BOTTLENECK) ===` in the terminal)*

**Output Snapshot (Section 3):**
```text
=== 3. MINIMUM CUT (BOTTLENECK) ===
S side (contains Source): ['Bengaluru', 'Hassan', 'Mandya', 'Mysuru', 'Tumakuru']
T side (contains Sink)  : ['Chitradurga', 'Hubballi', 'Shivamogga']
Bottleneck edges (S -> T):
  - Hassan -> Shivamogga (capacity = 10 trucks/hr)
  - Tumakuru -> Shivamogga (capacity = 6 trucks/hr)
  - Tumakuru -> Chitradurga (capacity = 12 trucks/hr)
Total Min-Cut Capacity  : 28 trucks/hr
```

> "Thank you, Zash. In **Section 3**, we compute the **Minimum Cut** of the network using NetworkX's `minimum_cut` function."
>
> "A cut partitions all vertices into two disjoint sets: **S**, which contains the source (Mysuru), and **T**, which contains the sink (Hubballi). Here:
> - **S side** has 5 cities: `Mysuru, Mandya, Bengaluru, Hassan, Tumakuru`.
> - **T side** has 3 cities: `Shivamogga, Chitradurga, Hubballi`."
>
> "Notice this is a **non-trivial bottleneck right in the middle** of the network—not just the edges leaving Mysuru (which total 55) or entering Hubballi (which total 42). Only **three edges** cross from S to T:
> 1. `Hassan -> Shivamogga` (10 trucks/hr)
> 2. `Tumakuru -> Shivamogga` (6 trucks/hr)
> 3. `Tumakuru -> Chitradurga` (12 trucks/hr)
>
> Adding them up gives **10 + 6 + 12 = 28 trucks per hour**."

---

### Section 4 — Max-Flow Min-Cut Theorem Verification
*(Point to `=== 4. THEOREM VERIFICATION ===` in the terminal)*

**Output Snapshot (Section 4):**
```text
=== 4. THEOREM VERIFICATION ===
Max flow (28) == Min cut capacity (28): Max-Flow Min-Cut Theorem verified
```

> "In **Section 4**, we verify the **Max-Flow Min-Cut Theorem** programmatically—not with a hardcoded print, but with a real Python `assert max_flow == cut_value` statement."
>
> "Since every truck leaving Mysuru must cross from S to T, flow can never exceed a cut's capacity. Achieving a flow of **28** that matches the minimum cut of **28** proves mathematically that **28 trucks/hr is strictly optimal**—no routing trick can push even one extra truck through."

---

### Section 5 — Hamiltonian Path & Shortest Route (TSP Bonus)
*(Point to `=== 5. HAMILTONIAN PATH & SHORTEST ROUTE (TSP BONUS) ===` in the terminal)*

**Output Snapshot (Section 5):**
```text
=== 5. HAMILTONIAN PATH & SHORTEST ROUTE (TSP BONUS) ===
Found 2 Hamiltonian path(s) in the directed graph (Mysuru -> Hubballi):
  - Mysuru -> Hassan -> Mandya -> Bengaluru -> Tumakuru -> Shivamogga -> Chitradurga -> Hubballi  (925 km)
  - Mysuru -> Mandya -> Bengaluru -> Hassan -> Tumakuru -> Shivamogga -> Chitradurga -> Hubballi  (1000 km)
Shortest Hamiltonian route (TSP): Mysuru -> Hassan -> Mandya -> Bengaluru -> Tumakuru -> Shivamogga -> Chitradurga -> Hubballi (925 km)
```

> "In **Section 5**, we included a bonus connecting to **Hamiltonian paths and the Travelling Salesman Problem** from our syllabus. Remember, an *Euler path* visits every edge once, whereas a **Hamiltonian path** visits every **vertex (city)** exactly once."
>
> "Because we have 6 intermediate cities between Mysuru and Hubballi, our function uses `itertools.permutations` to check all `6! = 720` possible visit orders in a few milliseconds (and automatically falls back to the undirected graph if no directed path exists)."
>
> "It finds **2 valid directed Hamiltonian paths** from Mysuru to Hubballi:
> - One taking **1000 km**, and
> - The **shortest Hamiltonian route (mini-TSP)** taking **925 km**: `Mysuru -> Hassan -> Mandya -> Bengaluru -> Tumakuru -> Shivamogga -> Chitradurga -> Hubballi`."

---

### Graph Visualization & Closing Line
*(Switch focus to the Matplotlib window / `network.png`)*

**Output Snapshot (Graph Visualization):**

![Mysuru to Hubballi Transport Network](../network.png)

> "Finally, here is our Matplotlib visualization of the network:
> - **Green** is the Source (`Mysuru`), **Orange** is the Sink (`Hubballi`), and **Light Blue** are intermediate cities.
> - Every edge is labeled with **Flow / Capacity**.
> - The **three thick red arrows** right down the middle (`12/12`, `6/6`, `10/10`) highlight our exact min-cut bottleneck—every single one is 100% saturated."
>
> "**In conclusion**: because those three red routes form the minimum cut, **increasing capacity on any non-bottleneck highway—like Mysuru to Mandya—will not increase the total flow at all**. To improve throughput, planners must specifically widen one of those three red bottleneck corridors. Thank you!"

### Optional Live-Edit Demo (If Teacher Asks "Can you prove it live?")
1. Open `transport_network.py` at **Line 23**: `("Tumakuru", "Chitradurga", 12, 130),`
2. Change `12` → `20`, save, and re-run `python transport_network.py`.
3. Show that **Max flow = Min cut** immediately jumps from **28 → 36 trucks/hr** (`10 + 6 + 20 = 36`).
4. *(Contrast)* Changing Line 14 `("Mysuru", "Mandya", 30, 45)` from `30` → `50` keeps max flow stuck at **28 trucks/hr**.

---

## Part 3 — Line-by-Line Code Explanation (With Commented Reference)

Use this section when a teacher points at the code during viva and asks *"What does this line do?"* Every block below matches the exact line numbers of `transport_network.py`.

---

### Block 1: Imports & Endpoints (`Lines 1–9`) — *Zash's Intro*

```python
# Line 1–2: Header comments & dependency install command
# Transport Networks in Graph Theory — Mysuru to Hubballi Road Network
# Requirements: pip install networkx matplotlib

import itertools                    # Line 4: Built-in library for generating permutations (used for Hamiltonian/TSP)
import matplotlib.pyplot as plt     # Line 5: Plotting library used to draw the graph and save network.png
import networkx as nx               # Line 6: Graph theory library providing DiGraph, Edmonds-Karp, and min-cut

SOURCE = "Mysuru"                   # Line 8: Starting vertex (s) where truck flow originates
SINK = "Hubballi"                   # Line 9: Ending vertex (t) where truck flow terminates
```

- **Line 4 (`itertools`)**: Part of Python's standard library (no install needed). Provides `itertools.permutations` for Section 5.
- **Lines 5–6 (`matplotlib`, `networkx`)**: The only two external libraries used in the project.
- **Lines 8–9 (`SOURCE`, `SINK`)**: Stored as constants at the top so we never hardcode `"Mysuru"` or `"Hubballi"` repeatedly inside functions.

---

### Block 2: Routes Data & Fixed Layout Coordinates (`Lines 11–39`) — *Zash's Intro & Section 1*

```python
# Lines 11–27: Editable list of all 13 directed edges as 4-tuples:
# (from_city, to_city, capacity_trucks_per_hr, distance_km)
ROUTES = [
    ("Mysuru", "Mandya", 30, 45),          # Line 14: High capacity leaving source (non-bottleneck)
    ("Mysuru", "Hassan", 25, 115),         # Line 15: Second corridor leaving source
    ("Mandya", "Bengaluru", 28, 100),      # Line 16: Eastern corridor toward Bengaluru
    ("Hassan", "Mandya", 10, 110),         # Line 17: Cross-link enabling a shorter Hamiltonian path
    ("Bengaluru", "Hassan", 12, 185),      # Line 18: NH 75 link (also enables second Hamiltonian path)
    ("Bengaluru", "Tumakuru", 25, 70),     # Line 19: NH 48 northbound toward Tumakuru
    ("Hassan", "Tumakuru", 15, 140),       # Line 20: Western-to-central feeder route
    ("Hassan", "Shivamogga", 10, 175),     # Line 21: [MIN-CUT BOTTLENECK #1] capacity = 10
    ("Tumakuru", "Shivamogga", 6, 210),    # Line 22: [MIN-CUT BOTTLENECK #2] capacity = 6
    ("Tumakuru", "Chitradurga", 12, 130),  # Line 23: [MIN-CUT BOTTLENECK #3] capacity = 12 (live-edit target!)
    ("Shivamogga", "Chitradurga", 10, 115),# Line 24: Internal link inside T side
    ("Shivamogga", "Hubballi", 20, 215),   # Line 25: High-capacity final leg into sink
    ("Chitradurga", "Hubballi", 22, 205),  # Line 26: High-capacity final leg into sink
]

# Lines 29–39: Manual (x, y) coordinates so Mysuru is on the left, Hubballi on the right,
# and ZERO edges cross each other (planar layout, identical on every run).
NODE_POS = {
    "Mysuru": (0.0, 0.0),                  # Line 31: Far left (Source)
    "Mandya": (1.6, 1.1),                  # Line 32: Upper-left
    "Hassan": (1.6, -1.1),                 # Line 33: Lower-left
    "Bengaluru": (3.2, 1.5),               # Line 34: Top-middle-left
    "Tumakuru": (4.8, 0.8),                # Line 35: Upper-middle-right
    "Shivamogga": (4.8, -1.2),             # Line 36: Lower-middle-right
    "Chitradurga": (6.5, 0.3),             # Line 37: Right-middle
    "Hubballi": (8.2, -0.3),               # Line 38: Far right (Sink)
}
```

- **Why keep `ROUTES` at the top?**: Makes it effortless to change a single number live during the demo without hunting through functions.
- **Why manual `NODE_POS` instead of random layout?**: Guarantees the graph looks identical every run, flows naturally left-to-right from Source to Sink, and has zero overlapping arrows or labels.

---

### Block 3: Building the Directed Weighted Graph (`Lines 42–47`) — *Zash's Section 1*

```python
def build_network():                                      # Line 42: Function to construct the NetworkX graph
    """Build a directed weighted graph (transport network) from ROUTES."""
    G = nx.DiGraph()                                      # Line 44: Creates an empty directed graph (no parallel edges)
    for u, v, cap, dist in ROUTES:                        # Line 45: Unpacks each 4-tuple from ROUTES
        G.add_edge(u, v, capacity=cap, distance=dist)     # Line 46: Adds directed edge u -> v with two weight attributes
    return G                                              # Line 47: Returns the completed graph object
```

- **Line 44 (`nx.DiGraph()`)**: `DiGraph` means *Directed Graph*. It automatically prevents parallel edges between the same ordered pair `(u, v)`, keeping it a simple directed graph.
- **Line 46 (`G.add_edge(...)`)**: Automatically creates nodes `u` and `v` if they don't exist yet, and attaches two attributes: `capacity` (used by `maximum_flow` and `minimum_cut`) and `distance` (used by `find_hamiltonian_paths`).

---

### Block 4: Brute-Force Hamiltonian Path & TSP Helper (`Lines 50–59`) — *Ujwal's Section 5*

```python
def find_hamiltonian_paths(graph, start, end):            # Line 50: Works on both directed and undirected graphs
    """Brute-force search using permutations for Hamiltonian paths from start to end."""
    middle = [n for n in graph.nodes() if n not in (start, end)]  # Line 52: Collects the 6 intermediate cities
    valid_paths = []                                      # Line 53: Stores tuples of (path, total_km)
    for order in itertools.permutations(middle):          # Line 54: Loops through all 6! = 720 orderings
        path = (start,) + order + (end,)                  # Line 55: Fixes Mysuru at start and Hubballi at end
        if all(graph.has_edge(path[i], path[i + 1]) for i in range(len(path) - 1)):  # Line 56: Checks every consecutive edge exists
            total_km = sum(graph[path[i]][path[i + 1]]["distance"] for i in range(len(path) - 1))  # Line 57: Sums distances in km
            valid_paths.append((path, total_km))          # Line 58: Saves valid Hamiltonian path + total distance
    return valid_paths                                    # Line 59: Returns all valid paths (empty list if none)
```

- **Line 52**: By keeping `start` (`Mysuru`) first and `end` (`Hubballi`) last, we only permute the `8 - 2 = 6` middle cities (`6! = 720` combinations instead of `8! = 40,320`).
- **Line 56 (`all(...)`)**: Verifies that every consecutive pair `(path[i], path[i+1])` is an actual edge in the graph. Because `order` is a permutation of all middle cities, every city is guaranteed to be visited **exactly once**.
- **Line 57 (`sum(...)`)**: Looks up the `"distance"` attribute on each edge along the valid path to compute total km for our mini-TSP comparison.

---

### Block 5: Matplotlib Visualization (`Lines 62–91`) — *Ujwal's Graph & Closing*

```python
def draw_network(G, flow_dict, cut_edges, max_flow):      # Line 62: Renders and saves the graph figure
    """Draw the transport network highlighting source, sink, and min-cut bottlenecks."""
    plt.figure(figsize=(12, 6))                           # Line 64: Wide 12x6 inch canvas so city names have room
    node_colors = [                                       # Lines 65–68: Assigns color per node
        "#66BB6A" if n == SOURCE else "#FFA726" if n == SINK else "#81D4FA"
        for n in G.nodes()                                #   Green = Source, Orange = Sink, Light Blue = Others
    ]
    edge_colors = ["red" if e in cut_edges else "gray" for e in G.edges()]  # Line 69: Red for min-cut, gray otherwise
    edge_widths = [3.2 if e in cut_edges else 1.6 for e in G.edges()]       # Line 70: Thicker line for bottleneck edges
    edge_labels = {(u, v): f"{flow_dict[u][v]}/{G[u][v]['capacity']}" for u, v in G.edges()}  # Line 71: "flow/cap" text

    nx.draw_networkx_nodes(G, NODE_POS, node_color=node_colors, node_size=3600, edgecolors="black")  # Line 73: Draw circles
    nx.draw_networkx_labels(G, NODE_POS, font_size=8.5, font_weight="bold")                          # Line 74: Draw city names
    nx.draw_networkx_edges(                               # Lines 75–78: Draw directed arrows stopping cleanly at node borders
        G, NODE_POS, edge_color=edge_colors, width=edge_widths,
        arrows=True, arrowsize=18, node_size=3600,
    )
    nx.draw_networkx_edge_labels(G, NODE_POS, edge_labels=edge_labels, font_size=8.5, rotate=False)  # Line 79: Horizontal labels

    plt.title(f"Max flow = Min cut = {max_flow} trucks/hr", fontsize=13, fontweight="bold")          # Line 81: Dynamic title
    plt.figtext(                                          # Lines 82–86: Bottom legend explaining colors & label format
        0.5, 0.02,
        "Green = Source | Orange = Sink | Red = Min-Cut Bottleneck | Labels = Flow / Capacity",
        ha="center", fontsize=9,
    )
    plt.margins(0.12)                                     # Line 87: Padding so circles aren't clipped at edges
    plt.axis("off")                                       # Line 88: Hides x/y coordinate axes
    plt.tight_layout(rect=[0, 0.05, 1, 1])                # Line 89: Leaves bottom 5% space for the legend
    plt.savefig("network.png", dpi=150)                   # Line 90: Saves high-res image copy before showing
    plt.show()                                            # Line 91: Opens interactive Matplotlib window
```

- **Line 71 (`edge_labels`)**: Dictionary mapping each `(u, v)` edge to a string like `"12/12"` (`flow/capacity`).
- **Line 77 (`node_size=3600`)**: Matches Line 73 so arrowheads stop cleanly at the outer edge of each city circle instead of getting hidden underneath it.
- **Line 79 (`rotate=False`)**: Keeps every edge label horizontal so it's readable without tilting your head.

---

### Block 6: `main()` — Section 1: Graph Basics (`Lines 94–102`) — *Zash's Section 1*

```python
def main():                                               # Line 94: Main driver function executing Steps 1 through 6
    G = build_network()                                   # Line 95: Builds the 8-node, 13-edge DiGraph

    # 1. Graph basics (Types of Graphs: simple, directed, weighted graph)
    print("=== 1. GRAPH BASICS ===")                      # Line 98: Section header
    print(f"Nodes (cities) : {G.number_of_nodes()} -> {', '.join(G.nodes())}")  # Line 99: Prints 8 cities
    print(f"Edges (routes) : {G.number_of_edges()}")      # Line 100: Prints 13 directed edges
    print("Graph type     : Simple, Directed, Weighted Graph (no self-loops or parallel edges)")  # Line 101: Syllabus tie-in
    print(f"Source -> Sink : {SOURCE} -> {SINK}\n")       # Line 102: Prints Mysuru -> Hubballi
```

- **Lines 99–100**: Calls `G.number_of_nodes()` and `G.number_of_edges()` dynamically—if you add or remove a route from `ROUTES`, these counts update automatically.

---

### Block 7: `main()` — Section 2: Maximum Flow (`Lines 104–116`) — *Zash's Section 2*

```python
    # 2. Max Flow using the Edmonds-Karp algorithm (BFS augmenting paths)
    print("=== 2. MAXIMUM FLOW (EDMONDS-KARP) ===")       # Line 105: Section header
    max_flow, flow_dict = nx.maximum_flow(                # Lines 106–108: Runs Edmonds-Karp max-flow algorithm
        G, SOURCE, SINK, flow_func=nx.algorithms.flow.edmonds_karp
    )
    print(f"Maximum Flow from {SOURCE} to {SINK}: {max_flow} trucks/hr\n")  # Line 109: Prints total max flow (28)
    print(f"{'Route':<28} {'Flow':>6} {'Capacity':>10} {'Status':>12}")     # Line 110: Formatted table header
    print("-" * 60)                                       # Line 111: Separator line
    for u, v, data in G.edges(data=True):                 # Line 112: Iterates over every edge + its attribute dict
        f = flow_dict[u][v]                               # Line 113: Looks up actual flow assigned on edge u -> v
        cap = data["capacity"]                            # Line 114: Looks up edge's capacity limit
        status = "SATURATED" if f == cap else "Available" # Line 115: Flags full edges where flow equals capacity
        print(f"{u + ' -> ' + v:<28} {f:>6} {cap:>10} {status:>12}")  # Line 116: Prints aligned table row
```

- **Lines 106–108 (`nx.maximum_flow`)**: Explicitly passes `flow_func=nx.algorithms.flow.edmonds_karp` so we know for certain Edmonds-Karp (BFS) is used. It returns two values:
  1. `max_flow` — integer total flow (`28`).
  2. `flow_dict` — nested dictionary where `flow_dict[u][v]` gives the flow on edge `u -> v`.
- **Line 115**: An edge is **SATURATED** when `flow == capacity` (zero residual forward capacity left).

---

### Block 8: `main()` — Section 3: Minimum Cut (`Lines 118–127`) — *Ujwal's Section 3*

```python
    # 3. Min Cut (partitioning vertices into S containing Source and T containing Sink)
    print("\n=== 3. MINIMUM CUT (BOTTLENECK) ===")        # Line 119: Section header
    cut_value, (S, T) = nx.minimum_cut(G, SOURCE, SINK)   # Line 120: Computes min cut value + vertex partition (S, T)
    cut_edges = [(u, v) for u in S for v in G.successors(u) if v in T]  # Line 121: Finds all edges crossing S -> T
    print(f"S side (contains Source): {sorted(S)}")       # Line 122: Prints source-side cities alphabetically
    print(f"T side (contains Sink)  : {sorted(T)}")       # Line 123: Prints sink-side cities alphabetically
    print("Bottleneck edges (S -> T):")                   # Line 124: Header for cut edges
    for u, v in cut_edges:                                # Line 125: Loops through the 3 bottleneck edges
        print(f"  - {u} -> {v} (capacity = {G[u][v]['capacity']} trucks/hr)")  # Line 126: Prints each edge & capacity
    print(f"Total Min-Cut Capacity  : {cut_value} trucks/hr")  # Line 127: Prints total cut capacity (28)
```

- **Line 120 (`nx.minimum_cut`)**: Unpacks `cut_value` (`28`) and the two sets `(S, T)` (`S` reachable from `Mysuru` in the residual graph, `T` unreachable).
- **Line 121 (`cut_edges`)**: For every node `u` in `S`, checks all its outgoing neighbors `v` (`G.successors(u)`) and keeps only those where `v` is in `T`. Those exact edges are the **min-cut bottleneck**.

---

### Block 9: `main()` — Section 4: Theorem Verification (`Lines 129–132`) — *Ujwal's Section 4*

```python
    # 4. Verification of the Max-Flow Min-Cut Theorem
    print("\n=== 4. THEOREM VERIFICATION ===")            # Line 130: Section header
    assert max_flow == cut_value, "Mismatch between max flow and min cut!"  # Line 131: Real runtime assertion
    print(f"Max flow ({max_flow}) == Min cut capacity ({cut_value}): Max-Flow Min-Cut Theorem verified")  # Line 132
```

- **Line 131 (`assert`)**: If `max_flow` ever differed from `cut_value`, Python would immediately raise an `AssertionError` and stop. Reaching Line 132 proves the check genuinely passed at runtime.

---

### Block 10: `main()` — Section 5: Hamiltonian Path & TSP (`Lines 134–148`) — *Ujwal's Section 5*

```python
    # 5. Hamiltonian Path & Shortest Route (mini Travelling Salesman Problem)
    print("\n=== 5. HAMILTONIAN PATH & SHORTEST ROUTE (TSP BONUS) ===")  # Line 135: Section header
    ham_paths = find_hamiltonian_paths(G, SOURCE, SINK)   # Line 136: Searches for directed Hamiltonian paths
    graph_label = "directed"                              # Line 137: Tracks which graph version succeeded
    if not ham_paths:                                     # Line 138: Fallback if no directed Hamiltonian path exists
        ham_paths = find_hamiltonian_paths(G.to_undirected(), SOURCE, SINK)  # Line 139: Retry on undirected graph
        graph_label = "undirected"                        # Line 140: Update label for printed message
    if ham_paths:                                         # Line 141: If at least one Hamiltonian path was found
        print(f"Found {len(ham_paths)} Hamiltonian path(s) in the {graph_label} graph ({SOURCE} -> {SINK}):")  # Line 142
        for path, dist in sorted(ham_paths, key=lambda x: x[1]):  # Line 143: Sorts paths shortest-distance first
            print(f"  - {' -> '.join(path)}  ({dist} km)")        # Line 144: Prints path and distance
        best_path, best_dist = min(ham_paths, key=lambda x: x[1]) # Line 145: Picks minimum-distance route (TSP)
        print(f"Shortest Hamiltonian route (TSP): {' -> '.join(best_path)} ({best_dist} km)")  # Line 146
    else:                                                 # Line 147: Fallback message if neither graph has one
        print(f"No Hamiltonian path found from {SOURCE} to {SINK} in directed or undirected graph.")  # Line 148
```

- **Lines 138–140 (`G.to_undirected()`)**: Safety fallback! In our default graph, 2 directed paths exist so this block is skipped—but if someone removes a directed edge during experimentation, the script gracefully checks two-way roads instead of crashing.
- **Line 145 (`min(..., key=lambda x: x[1])`)**: Each item in `ham_paths` is `(path, total_km)`, so `x[1]` compares by total distance in km to pick the optimal **925 km** route.

---

### Block 11: Visualization Call & Entry-Point Guard (`Lines 150–155`) — *Ujwal's Closing*

```python
    # 6. Visualization (saves network.png and opens interactive matplotlib window)
    draw_network(G, flow_dict, set(cut_edges), max_flow)  # Line 151: Converts cut_edges to a set for O(1) lookup & plots


if __name__ == "__main__":                                # Line 154: Standard Python guard
    main()                                                # Line 155: Runs main() only when executed directly
```

- **Line 151 (`set(cut_edges)`)**: Passing `cut_edges` as a `set` makes `e in cut_edges` inside `draw_network` clean and fast.
- **Lines 154–155 (`if __name__ == "__main__":`)**: Ensures `main()` runs when you execute `python transport_network.py`, but does *not* auto-run if another script imports helper functions like `build_network()`.
