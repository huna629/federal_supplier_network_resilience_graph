
import networkx as nx

def baseline_centrality(G):
    return nx.degree_centrality(G)
