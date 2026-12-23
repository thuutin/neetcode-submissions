class MyHashMap:

    def __init__(self):
        self.S = 1000
        self.mh = [None] * self.S

    def put(self, key: int, value: int) -> None:
        if self.get(key) != -1:
            self.remove(key)
        index = key % self.S
        if not self.mh[index]:
            self.mh[index] = []
        self.mh[index].append((key, value))

    def get(self, key: int) -> int:
        index = key % self.S
        if not self.mh[index]:
            self.mh[index] = []
        for k, v in self.mh[index]:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        if self.get(key) != -1:
            index = key % self.S
            for i, (k, v) in enumerate(self.mh[index]):
                if k == key:
                    del self.mh[index][i]


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)