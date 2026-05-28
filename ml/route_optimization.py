import networkx as nx

G = nx.Graph()

routes = [
    ("Dhaka", "Rajshahi", 245),
    ("Dhaka", "Khulna", 300),
    ("Rajshahi", "Khulna", 180),
]

for source, target, weight in routes:
    G.add_edge(source, target, weight=weight)

path = nx.shortest_path(G, "Dhaka", "Khulna", weight="weight")

print("Optimal Route:", path)