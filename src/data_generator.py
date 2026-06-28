
import numpy as np
import networkx as nx

def generate_supplier_graph(n_suppliers=50, seed=42):
    np.random.seed(seed)
    G = nx.erdos_renyi_graph(n_suppliers, 0.08, seed=seed, directed=True)
    for u, v in G.edges():
        G[u][v]['cost'] = float(np.random.rand())
        G[u][v]['risk'] = float(np.random.rand())
    return G
