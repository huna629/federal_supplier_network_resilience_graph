
from src.data_generator import generate_supplier_graph

def test_graph():
    G = generate_supplier_graph()
    assert len(G.nodes()) > 0
