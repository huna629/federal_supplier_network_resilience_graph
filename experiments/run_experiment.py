
from src.data_generator import generate_supplier_graph
from src.baseline import baseline_centrality
from src.model import resilience_score
from src.evaluation import evaluate

def main():
    G = generate_supplier_graph()
    baseline = baseline_centrality(G)
    improved = resilience_score(G)

    print("Baseline:", evaluate(baseline))
    print("Improved:", evaluate(improved))

if __name__ == "__main__":
    main()
