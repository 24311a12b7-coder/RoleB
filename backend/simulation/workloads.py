import random

def generate(kind, size, keys, seed=42):
    rng = random.Random(seed)
    n = len(keys)
    if kind == "uniform":
        return [rng.choice(keys) for _ in range(size)]
    if kind == "sequential":
        return [keys[i % n] for i in range(size)]
    if kind == "zipfian":
        weights = [1 / (rank ** 1.1) for rank in range(1, n + 1)]
        return rng.choices(keys, weights=weights, k=size)
    if kind == "recency":
        # A small working set that slowly drifts through the catalog
        window = min(10, n)
        return [keys[(i // 20 + rng.randrange(window)) % n] for i in range(size)]
    raise ValueError(f"unknown workload: {kind}")