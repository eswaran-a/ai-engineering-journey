class ResponseCache:

    def __init__(self):
        self.cache = {}
        self.hits = 0
        self.misses = 0

    def get(self, key):
        if key in self.cache:
            self.hits += 1
            return self.cache.get(key)

        self.misses += 1
        return None

    def set(self, key, value):
        self.cache[key] = value

    def clear(self):
        self.cache.clear()

    def size(self):
        return len(self.cache)

    def stats(self):
        return {
            "hits": self.hits,
            "misses": self.misses,
            "total_requests": self.hits + self.misses
        }

    def hit_rate(self):
        total = self.hits + self.misses

        if total == 0:
            return 0

        return (self.hits / total) * 100