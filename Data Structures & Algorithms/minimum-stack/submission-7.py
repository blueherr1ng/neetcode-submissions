from collections import deque

class MinStack:

    def __init__(self):
        self.stack = deque()

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, val))
        else:
            _, lastmin = self.stack[-1]
            self.stack.append((val, min(lastmin, val)))  

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        val, _ = self.stack[-1]
        return val

    def getMin(self) -> int:
        _, mini = self.stack[-1]
        return mini
        
