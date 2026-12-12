from algorithms.interfaces import CachePolicy

class FIFOCache(CachePolicy):
    def get(self, key):
        # TODO (Role A): return (True, value) on a hit, else (False, None)
        raise NotImplementedError("Role A: FIFOCache.get")

    def put(self, key, value):
        # TODO (Role A): if full, evict the oldest inserted key and return it
        raise NotImplementedError("Role A: FIFOCache.put")

    def keys(self):
        # TODO (Role A): return the cached keys, next to be evicted first
        raise NotImplementedError("Role A: FIFOCache.keys")

class LRUCache(CachePolicy):
    def get(self, key):
        # TODO (Role A): on a hit, mark the key as most recently used
        raise NotImplementedError("Role A: LRUCache.get")

    def put(self, key, value):
        # TODO (Role A): if full, evict the least recently used key and return it
        raise NotImplementedError("Role A: LRUCache.put")

    def keys(self):
        # TODO (Role A): return the cached keys, least recently used first
        raise NotImplementedError("Role A: LRUCache.keys")

class LFUCache(CachePolicy):
    def get(self, key):
        # TODO (Role A): on a hit, increase the key's frequency
        raise NotImplementedError("Role A: LFUCache.get")

    def put(self, key, value):
        # TODO (Role A): if full, evict the lowest frequency (tie: least recent)
        raise NotImplementedError("Role A: LFUCache.put")

    def keys(self):
        # TODO (Role A): return the cached keys, next to be evicted first
        raise NotImplementedError("Role A: LFUCache.keys")

POLICIES = {"FIFO": FIFOCache, "LRU": LRUCache, "LFU": LFUCache}