class MinStack:

    def __init__(self):
        self.minStack = []
        self.minVal = 2147483647

    def push(self, val: int) -> None:
        self.minStack.append(val)
        self.minVal = min(self.minVal, val)

    def pop(self) -> None:
        self.minStack.pop()
        self.minVal = min(self.minStack) if len(self.minStack) > 0 else 2147483647
    def top(self) -> int:
        return self.minStack[-1]

    def getMin(self) -> int:
        return self.minVal
