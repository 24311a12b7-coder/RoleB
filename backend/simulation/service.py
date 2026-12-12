def simulate(cache, requests, catalog, include_steps=True):
    hits = misses = evictions = 0
    steps = []
    for i, key in enumerate(requests, 1):
        hit, _ = cache.get(key)
        evicted = None
        if hit:
            hits += 1
        else:
            misses += 1
            evicted = cache.put(key, catalog.fetch(key))
            if evicted is not None:
                evictions += 1
        if include_steps:
            steps.append({"index": i, "key": key, "hit": hit,
                          "evicted": evicted, "cache": cache.keys()})
    total = len(requests)
    return {"total_requests": total, "hits": hits, "misses": misses,
            "evictions": evictions, "data_source_reads": misses,
            "hit_ratio": round(hits / total, 4) if total else 0.0,
            "miss_ratio": round(misses / total, 4) if total else 0.0,
            "steps": steps}