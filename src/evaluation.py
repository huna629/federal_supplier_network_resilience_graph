
import numpy as np

def evaluate(scores):
    vals = list(scores.values())
    return {
        "mean_score": float(np.mean(vals)),
        "max_score": float(np.max(vals))
    }
