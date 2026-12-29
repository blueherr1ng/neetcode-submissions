from collections import deque

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = deque()
        for o in operations:
            if o == "C":
                stack.pop()
            elif o == "+":
                y,x = stack[-1],stack[-2]
                stack.append(x+y)
            elif o == "D":
                x = stack[-1]
                stack.append(2*x)
            else:
                stack.append(int(o))
        res = 0
        while len(stack)>0:
            res+=stack.pop()
        return res
