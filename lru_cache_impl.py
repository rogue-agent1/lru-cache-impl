#!/usr/bin/env python3
"""LRU Cache implementation with CLI demo."""
import sys
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity
        self.hits = self.misses = 0
    def get(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
            self.hits += 1
            return self.cache[key]
        self.misses += 1
        return None
    def put(self, key, value):
        if key in self.cache: self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity: self.cache.popitem(last=False)
    def stats(self):
        total = self.hits + self.misses
        ratio = self.hits / total * 100 if total else 0
        return f"Hits: {self.hits} | Misses: {self.misses} | Ratio: {ratio:.1f}% | Size: {len(self.cache)}/{self.capacity}"

if __name__ == '__main__':
    cap = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    cache = LRUCache(cap)
    print(f"LRU Cache (capacity={cap}). Commands: get <key>, put <key> <val>, stats, dump, quit")
    while True:
        try: line = input('> ').split()
        except EOFError: break
        if not line: continue
        cmd = line[0]
        if cmd == 'quit': break
        elif cmd == 'get': print(cache.get(line[1]))
        elif cmd == 'put': cache.put(line[1], ' '.join(line[2:])); print("OK")
        elif cmd == 'stats': print(cache.stats())
        elif cmd == 'dump': print(dict(cache.cache))
