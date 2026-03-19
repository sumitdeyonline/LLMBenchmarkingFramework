def compute_cost(tokens, cost_per_1k):
    return (tokens / 1000) * cost_per_1k
