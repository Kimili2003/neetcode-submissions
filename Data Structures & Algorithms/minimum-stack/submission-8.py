class MinStack:

    def __init__(self):
        self.sort_miniStack, self.stack = [], []

    def push(self, val: int) -> None:
        self.sort_miniStack.append(val)
        self.stack.append(val)
        self.sort_miniStack = sorted(self.sort_miniStack)

    def pop(self) -> None:
        ans = self.stack.pop()
        self.sort_miniStack.remove(ans)


    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.sort_miniStack[0]
        
