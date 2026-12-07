class MinStack:

    def __init__(self):
        self.stack = []
        self.stack2 = []
    def push(self, val: int) -> None:
        if not self.stack and not self.stack2:
            self.stack.append(val)
            self.stack2.append(val)
        elif self.stack:
            self.stack.append(val)
            min_val = min(val,self.stack2[-1])
            self.stack2.append(min_val)

    def pop(self) -> None:
        self.stack.pop()
        self.stack2.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.stack2[-1]
