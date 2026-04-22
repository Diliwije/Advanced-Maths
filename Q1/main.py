import networkx as nx
import matplotlib.pyplot as plt

# Function to find the maximum clique (Bron-Kerbosch Algorithm)
def find_maximum_clique(graph):
    max_clique = set()

    def bron_kerbosch(R, P, X):
        nonlocal max_clique
        if not P and not X:
            if len(R) > len(max_clique):
                max_clique = R
            return

        for v in list(P):
            neighbors = set(graph.get(v, []))
            bron_kerbosch(R | {v}, P & neighbors, X & neighbors)
            P.remove(v)
            X.add(v)

    all_nodes = set(graph.keys())
    bron_kerbosch(set(), all_nodes, set())
    return max_clique

# Function to get dynamic graph input from the user
def get_graph_input():
    graph = {}
    print("--- Maximum Clique Finder & Visualizer ---")

    try:
        num_edges = int(input("How many edges does your graph have? : "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return None

    print("\nEnter each edge as two nodes separated by a space (e.g., 1 2):")
    for i in range(num_edges):
        while True:
            edge_input = input(f"Edge {i+1}: ").strip().split()
            if len(edge_input) == 2:
                u, v = edge_input[0], edge_input[1]

                if u not in graph:
                    graph[u] = []
                if v not in graph:
                    graph[v] = []

                graph[u].append(v)
                graph[v].append(u)
                break
            else:
                print("Invalid input! Please enter exactly two nodes separated by a space.")

    return graph

# Function to visualize the graph
def visualize_graph(graph_dict, max_clique):
    # Create a NetworkX graph object from our dictionary
    G = nx.Graph(graph_dict)

    # Define colors for the nodes
    node_colors = []
    for node in G.nodes():
        if node in max_clique:
            node_colors.append('red') # Highlight clique nodes in red
        else:
            node_colors.append('lightblue') # Other nodes in light blue

    # Set up the plot
    plt.figure(figsize=(8, 6))

    # spring_layout positions the nodes so they look nicely spaced out
    pos = nx.spring_layout(G, seed=42)

    # Draw the graph
    nx.draw(G, pos,
            with_labels=True,
            node_color=node_colors,
            node_size=1000,
            font_size=12,
            font_weight='bold',
            edge_color='gray',
            linewidths=2,
            edgecolors='black') # Adds a black border to nodes

    plt.title(f"Maximum Clique Size: {len(max_clique)}\n(Clique highlighted in RED)", fontsize=14)

    # Show the window with the visualization
    print("\nOpening the visualization window... (Close the window to end the program)")
    plt.show()

# Main execution block
if __name__ == "__main__":
    user_graph = get_graph_input()

    if user_graph:
        largest_clique = find_maximum_clique(user_graph)

        print("\n--- Result ---")
        if len(largest_clique) > 0:
            print(f"The maximum clique is: {largest_clique}")
            print(f"Size of the maximum clique: {len(largest_clique)}")

            # Call the visualization function
            visualize_graph(user_graph, largest_clique)
        else:
            print("No cliques found (empty graph).")
