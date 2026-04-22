import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms.approximation import steiner_tree

def solve_steiner_tree():
    print("--- Steiner Tree Solver & Visualizer ---")
    G = nx.Graph()

    # 1. Getting graph edges from user
    try:
        num_edges = int(input("How many edges in the graph? : "))
        print("Enter edges as 'u v weight' (e.g., 1 2 5):")
        for i in range(num_edges):
            u, v, w = input(f"Edge {i+1}: ").split()
            G.add_edge(u, v, weight=float(w))

        # 2. Getting terminal nodes from user
        terminals = input("\nEnter Terminal nodes separated by space (e.g., 1 3 5): ").split()

        # Checking if all terminals exist in the graph
        for t in terminals:
            if t not in G:
                print(f"Error: Node {t} is not in the graph!")
                return

    except ValueError:
        print("Invalid input. Please enter numbers for weight and edges.")
        return

    # 3. Finding the Steiner Tree (using approximation)
    # This returns a subgraph that is the Steiner Tree
    st_tree = steiner_tree(G, terminals, weight='weight')

    total_cost = st_tree.size(weight='weight')
    print(f"\n--- Result ---")
    print(f"Nodes in Steiner Tree: {list(st_tree.nodes())}")
    print(f"Total Steiner Tree Cost: {total_cost}")

    # 4. Visualization
    visualize_result(G, st_tree, terminals)

def visualize_result(G, st_tree, terminals):
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(10, 7))

    # Draw all edges of original graph (faint gray)
    nx.draw_networkx_edges(G, pos, alpha=0.2, edge_color='gray', style='dashed')

    # Draw Steiner Tree edges (bold blue)
    nx.draw_networkx_edges(G, pos, edgelist=st_tree.edges(), width=3, edge_color='blue')

    # Node coloring logic
    node_colors = []
    for node in G.nodes():
        if node in terminals:
            node_colors.append('red')       # Terminals are Red
        elif node in st_tree.nodes():
            node_colors.append('green')     # Steiner Points are Green
        else:
            node_colors.append('lightblue') # Other nodes are Light Blue

    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=800)
    nx.draw_networkx_labels(G, pos, font_size=12, font_family="sans-serif")

    # Draw edge weights
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title(f"Steiner Tree Visualization\n(Red: Terminals, Green: Steiner Nodes, Cost: {st_tree.size(weight='weight')})")
    print("\nOpening visualization window...")
    plt.show()

if __name__ == "__main__":
    solve_steiner_tree()
