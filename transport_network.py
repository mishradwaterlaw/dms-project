# Transport Networks in Graph Theory — Mysuru to Hubballi Road Network
# Requirements: pip install networkx matplotlib

import itertools
import matplotlib.pyplot as plt
import networkx as nx

SOURCE = "Mysuru"
SINK = "Hubballi"

# Road network routes: (from_city, to_city, capacity_trucks_per_hr, distance_km)
# Edit any capacity below to test how the bottleneck and max flow change.
ROUTES = [
    ("Mysuru", "Mandya", 30, 45),
    ("Mysuru", "Hassan", 25, 115),
    ("Mandya", "Bengaluru", 28, 100),
    ("Hassan", "Mandya", 10, 110),
    ("Bengaluru", "Hassan", 12, 185),
    ("Bengaluru", "Tumakuru", 25, 70),
    ("Hassan", "Tumakuru", 15, 140),
    ("Hassan", "Shivamogga", 10, 175),
    ("Tumakuru", "Shivamogga", 6, 210),
    ("Tumakuru", "Chitradurga", 12, 130),
    ("Shivamogga", "Chitradurga", 10, 115),
    ("Shivamogga", "Hubballi", 20, 215),
    ("Chitradurga", "Hubballi", 22, 205),
]

# Fixed coordinates (left-to-right from Source to Sink) so the layout stays clean
NODE_POS = {
    "Mysuru": (0.0, 0.0),
    "Mandya": (1.6, 1.1),
    "Hassan": (1.6, -1.1),
    "Bengaluru": (3.2, 1.5),
    "Tumakuru": (4.8, 0.8),
    "Shivamogga": (4.8, -1.2),
    "Chitradurga": (6.5, 0.3),
    "Hubballi": (8.2, -0.3),
}


def build_network():
    """Build a directed weighted graph (transport network) from ROUTES."""
    G = nx.DiGraph()
    for u, v, cap, dist in ROUTES:
        G.add_edge(u, v, capacity=cap, distance=dist)
    return G


def find_hamiltonian_paths(graph, start, end):
    """Brute-force search using permutations for Hamiltonian paths from start to end."""
    middle = [n for n in graph.nodes() if n not in (start, end)]
    valid_paths = []
    for order in itertools.permutations(middle):
        path = (start,) + order + (end,)
        if all(graph.has_edge(path[i], path[i + 1]) for i in range(len(path) - 1)):
            total_km = sum(graph[path[i]][path[i + 1]]["distance"] for i in range(len(path) - 1))
            valid_paths.append((path, total_km))
    return valid_paths


def draw_network(G, flow_dict, cut_edges, max_flow):
    """Draw the transport network highlighting source, sink, and min-cut bottlenecks."""
    plt.figure(figsize=(12, 6))
    node_colors = [
        "#66BB6A" if n == SOURCE else "#FFA726" if n == SINK else "#81D4FA"
        for n in G.nodes()
    ]
    edge_colors = ["red" if e in cut_edges else "gray" for e in G.edges()]
    edge_widths = [3.2 if e in cut_edges else 1.6 for e in G.edges()]
    edge_labels = {(u, v): f"{flow_dict[u][v]}/{G[u][v]['capacity']}" for u, v in G.edges()}

    nx.draw_networkx_nodes(G, NODE_POS, node_color=node_colors, node_size=3600, edgecolors="black")
    nx.draw_networkx_labels(G, NODE_POS, font_size=8.5, font_weight="bold")
    nx.draw_networkx_edges(
        G, NODE_POS, edge_color=edge_colors, width=edge_widths,
        arrows=True, arrowsize=18, node_size=3600,
    )
    nx.draw_networkx_edge_labels(G, NODE_POS, edge_labels=edge_labels, font_size=8.5, rotate=False)

    plt.title(f"Max flow = Min cut = {max_flow} trucks/hr", fontsize=13, fontweight="bold")
    plt.figtext(
        0.5, 0.02,
        "Green = Source | Orange = Sink | Red = Min-Cut Bottleneck | Labels = Flow / Capacity",
        ha="center", fontsize=9,
    )
    plt.margins(0.12)
    plt.axis("off")
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    plt.savefig("network.png", dpi=150)
    plt.show()


def main():
    G = build_network()

    # 1. Graph basics (Types of Graphs: simple, directed, weighted graph)
    print("=== 1. GRAPH BASICS ===")
    print(f"Nodes (cities) : {G.number_of_nodes()} -> {', '.join(G.nodes())}")
    print(f"Edges (routes) : {G.number_of_edges()}")
    print("Graph type     : Simple, Directed, Weighted Graph (no self-loops or parallel edges)")
    print(f"Source -> Sink : {SOURCE} -> {SINK}\n")

    # 2. Max Flow using the Edmonds-Karp algorithm (BFS augmenting paths)
    print("=== 2. MAXIMUM FLOW (EDMONDS-KARP) ===")
    max_flow, flow_dict = nx.maximum_flow(
        G, SOURCE, SINK, flow_func=nx.algorithms.flow.edmonds_karp
    )
    print(f"Maximum Flow from {SOURCE} to {SINK}: {max_flow} trucks/hr\n")
    print(f"{'Route':<28} {'Flow':>6} {'Capacity':>10} {'Status':>12}")
    print("-" * 60)
    for u, v, data in G.edges(data=True):
        f = flow_dict[u][v]
        cap = data["capacity"]
        status = "SATURATED" if f == cap else "Available"
        print(f"{u + ' -> ' + v:<28} {f:>6} {cap:>10} {status:>12}")

    # 3. Min Cut (partitioning vertices into S containing Source and T containing Sink)
    print("\n=== 3. MINIMUM CUT (BOTTLENECK) ===")
    cut_value, (S, T) = nx.minimum_cut(G, SOURCE, SINK)
    cut_edges = [(u, v) for u in S for v in G.successors(u) if v in T]
    print(f"S side (contains Source): {sorted(S)}")
    print(f"T side (contains Sink)  : {sorted(T)}")
    print("Bottleneck edges (S -> T):")
    for u, v in cut_edges:
        print(f"  - {u} -> {v} (capacity = {G[u][v]['capacity']} trucks/hr)")
    print(f"Total Min-Cut Capacity  : {cut_value} trucks/hr")

    # 4. Verification of the Max-Flow Min-Cut Theorem
    print("\n=== 4. THEOREM VERIFICATION ===")
    assert max_flow == cut_value, "Mismatch between max flow and min cut!"
    print(f"Max flow ({max_flow}) == Min cut capacity ({cut_value}): Max-Flow Min-Cut Theorem verified")

    # 5. Hamiltonian Path & Shortest Route (mini Travelling Salesman Problem)
    print("\n=== 5. HAMILTONIAN PATH & SHORTEST ROUTE (TSP BONUS) ===")
    ham_paths = find_hamiltonian_paths(G, SOURCE, SINK)
    graph_label = "directed"
    if not ham_paths:
        ham_paths = find_hamiltonian_paths(G.to_undirected(), SOURCE, SINK)
        graph_label = "undirected"
    if ham_paths:
        print(f"Found {len(ham_paths)} Hamiltonian path(s) in the {graph_label} graph ({SOURCE} -> {SINK}):")
        for path, dist in sorted(ham_paths, key=lambda x: x[1]):
            print(f"  - {' -> '.join(path)}  ({dist} km)")
        best_path, best_dist = min(ham_paths, key=lambda x: x[1])
        print(f"Shortest Hamiltonian route (TSP): {' -> '.join(best_path)} ({best_dist} km)")
    else:
        print(f"No Hamiltonian path found from {SOURCE} to {SINK} in directed or undirected graph.")

    # 6. Visualization (saves network.png and opens interactive matplotlib window)
    draw_network(G, flow_dict, set(cut_edges), max_flow)


if __name__ == "__main__":
    main()
