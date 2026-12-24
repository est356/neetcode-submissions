class MinStack:
    stack = []
    minValue = []
    def __init__(self):
        self.stack = []
        self.minValue = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minValue) != 0:
            self.minValue.append(min(val, self.minValue[-1]))
        else:
            self.minValue.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minValue.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minValue[-1]

        
