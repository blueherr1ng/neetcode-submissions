from collections import deque

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = deque()
        for t in tokens:
            if t == "+":
                y, x = stack.pop(), stack.pop()
                stack.append(x+y)
            elif t == "-":
                y, x = stack.pop(), stack.pop()
                stack.append(x-y)
            elif t == "*":
                y, x = stack.pop(), stack.pop()
                stack.append(x*y)
            elif t == "/":
                y, x = stack.pop(), stack.pop()
                stack.append(int(x/y))
            else:
                #t should be a number
                n = int(t)
                stack.append(n)
        return stack.pop()