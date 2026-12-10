class MyHashSet:

    def __init__(self):
        self.SIZE = 1000
        self.buckets = [[] for _ in range(self.SIZE)]
        
    def _hash(self, key: int) -> int:
        return key % self.SIZE

    def add(self, key: int) -> None:
        h = self._hash(key)
        
        if key not in self.buckets[h]:
            self.buckets[h].append(key)
        

    def remove(self, key: int) -> None:
        h = self._hash(key)
        if key in self.buckets[h]:
            self.buckets[h].remove(key)       

    def contains(self, key: int) -> bool:
        h = self._hash(key)
        return key in self.buckets[h]
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)