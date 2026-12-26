class DynamicArray:
    
    def __init__(self, capacity: int):
        self.array = [0] * capacity
        self.capacity = capacity
        self.length = 0
    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
       
        if self.length >= self.capacity:
            self.resize()
        self.array[self.length] = n
        self.length += 1

    def popback(self) -> int:
        self.length -= 1
        if self.length < 0:
            return 0
        res = self.array[self.length]
        
        return res
    def resize(self) -> None:
        self.array.extend([0] * self.capacity)
        self.capacity += self.capacity
    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity