import networkx as nx

G = nx.Graph()

G.add_weighted_edges_from([
    ("S1", "S2", 2),
    ("S1", "S3", 1),
    ("S2", "S4", 2),
    ("S3", "S5", 2),
    ("S4", "S6", 1),
    ("S5", "S6", 2)
])

def reactive_routing(source, destination):
    print("\nREACTIVE ROUTING")
    path = nx.shortest_path(G, source, destination)
    print("Route:", path)
    return path

def shortest_path_routing(source, destination):
    print("\nSHORTEST PATH ROUTING")
    path = nx.shortest_path(
        G, source, destination, weight="weight"
    )
    print("Route:", path)
    print("Total Cost:", nx.shortest_path_length(
        G, source, destination, weight="weight"
    ))
    return path

reactive_routing("S1", "S6")
shortest_path_routing("S1", "S6")