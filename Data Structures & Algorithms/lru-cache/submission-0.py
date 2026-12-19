class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.cap=0
        self.numset={}

    def get(self, key: int) -> int:
        if key not in self.numset:
            return -1
        value=self.numset.pop(key)
        self.numset[key]=value
        return value


    def put(self, key: int, value: int) -> None:
        if key in self.numset:
            self.numset.pop(key)
        elif len(self.numset)==self.capacity:
            oldest=next(iter(self.numset))
            del self.numset[oldest]
        self.numset[key]=value
