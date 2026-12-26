class MinStack:

    def __init__(self):
        self.stack = []
        self.minNum = None
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minNum == None:
            self.minNum = val
        else: 
            self.minNum = min(val, self.minNum)

    def pop(self) -> None:
        x = self.stack.pop()
        if x == self.minNum:
            self.minNum = None
            for n in self.stack:
                if self.minNum == None:
                    self.minNum = n
                else: 
                    self.minNum = min(n, self.minNum)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minNum
        