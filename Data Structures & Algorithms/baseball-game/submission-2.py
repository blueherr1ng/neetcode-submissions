from collections import deque

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = deque()
        for o in operations:
            if o == "C":
                stack.pop()
            elif o == "+":
                stack.append(stack[-1]+stack[-2])
            elif o == "D":
                stack.append(2*stack[-1])
            else:
                stack.append(int(o))
        res = 0
        while len(stack)>0:
            res+=stack.pop()
        return res
