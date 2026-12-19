
import networkx as nx
import matplotlib.pyplot as plt

# Create network
G = nx.Graph()

# Create 6 switches
switches = [f"S{i}" for i in range(1, 7)]

# Create 12 hosts
clients = [f"h{i}" for i in range(1, 7)]
attackers = [f"h{i}" for i in range(7, 11)]
servers = [f"h{i}" for i in range(11, 13)]

# Add nodes
G.add_nodes_from(switches, type="switch")
G.add_nodes_from(clients, type="client")
G.add_nodes_from(attackers, type="attacker")
G.add_nodes_from(servers, type="server")

# Connect switches
links = [
    ("S1", "S2"),
    ("S1", "S3"),
    ("S2", "S4"),
    ("S3", "S5"),
    ("S4", "S6"),
    ("S5", "S6")
]

G.add_edges_from(links)

# Connect hosts to switches
for i, host in enumerate(clients):
    G.add_edge(host, switches[i % 6])

for i, host in enumerate(attackers):
    G.add_edge(host, switches[i % 6])

for i, host in enumerate(servers):
    G.add_edge(host, switches[(i + 4) % 6])

# Print topology
print("SDN NETWORK TOPOLOGY")
print("--------------------")
print("Switches:", len(switches))
print("Clients:", len(clients))
print("Attackers:", len(attackers))
print("Servers:", len(servers))
print("Total Hosts:", len(clients) + len(attackers) + len(servers))
print("Total Network Links:", G.number_of_edges())

# Draw topology
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_size=1200)
plt.title("Python SDN Network Topology")
plt.show()
