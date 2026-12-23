class MyHashSet:

    def __init__(self):
        self.S = 1000
        self.mh = [None] * self.S
        

    def add(self, key: int) -> None:
        if self.contains(key):
            return
        index = key % self.S
        if not self.mh[index]:
            self.mh[index] = []
        self.mh[index].append(key)

    def remove(self, key: int) -> None:
        if self.contains(key):
            index = key % self.S
            self.mh[index].remove(key)

    def contains(self, key: int) -> bool:
        index = key % self.S
        if not self.mh[index]:
            self.mh[index] = []
        return key in self.mh[index]


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)