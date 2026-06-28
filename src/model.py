
def resilience_score(G):
    score = {}
    for n in G.nodes():
        if G.is_directed():
            score[n] = len(list(G.successors(n)))
        else:
            score[n] = len(list(G.neighbors(n)))
    return score
