"""
All-Pairs Shortest Paths via Floyd's Algorithm (Problem 6-22)

Computes shortest routes and distances across a 7-node network (in miles)
with unidirectional arcs (7, 6) and (6, 4), evaluating shortest paths for
node pairs (1 -> 7), (7 -> 1), and (6 -> 7).
"""

import networkx as nx

G = nx.DiGraph()

# bidirectional edges
G.add_weighted_edges_from([
    (1,2,5),(2,1,5),
    (1,3,3),(3,1,3),
    (2,3,1),(3,2,1),
    (2,4,5),(4,2,5),
    (3,4,7),(4,3,7),
    (2,5,2),(5,2,2),
    (4,5,3),(5,4,3),
    (5,6,1),(6,5,1),
    (4,7,3),(7,4,3),
    (3,7,12),(7,3,12)
])

# one-way edges
G.add_weighted_edges_from([
    (6,4,1),
    (7,6,4)
])

print(nx.shortest_path(G,6,7,weight="weight"))
print(nx.shortest_path_length(G,6,7,weight="weight"))
