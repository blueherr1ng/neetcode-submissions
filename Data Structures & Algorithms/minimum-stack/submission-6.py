from collections import deque

class MinStack:

    def __init__(self):
        self.m = None
        self.stack = deque([])

    def push(self, val: int) -> None:
        if self.m is None:
            self.m = val
        else:
            self.m = min(self.m, val)
        self.stack.append(val)

    def pop(self) -> None:
        v = self.stack.pop()
        if self.m == v:
            if len(self.stack) == 0: self.m = None
            else: self.m = min(self.stack)

    def top(self) -> int:
        return self.stack[len(self.stack)-1]

    def getMin(self) -> int:
        return self.m
