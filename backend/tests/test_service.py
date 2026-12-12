from database.catalog import Catalog
from simulation.service import simulate
from simulation.workloads import generate

class TinyFIFO:
    def __init__(self, capacity):
        self.capacity, self.data = capacity, {}
    def get(self, key):
        return key in self.data, self.data.get(key)
    def put(self, key, value):
        old = None
        if len(self.data) >= self.capacity:
            old = next(iter(self.data))
            del self.data[old]
        self.data[key] = value
        return old
    def keys(self):
        return list(self.data)

def test_cache_aside_counts():
    r = simulate(TinyFIFO(2), list("ABAC"), Catalog())
    assert (r["hits"], r["misses"], r["evictions"]) == (1, 3, 1)
    assert r["steps"][-1]["evicted"] == "A"

def test_same_seed_same_workload():
    keys = list("ABCDEFGHIJKL")
    assert generate("zipfian", 100, keys) == generate("zipfian", 100, keys)