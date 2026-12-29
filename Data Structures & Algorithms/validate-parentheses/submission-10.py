from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        for p in s:
            if p == "(" or p =="[" or p =="{":
                stack.append(p)
            else:
                if len(stack)==0: return False
                if p ==")" and stack.pop()!="(": return False
                if p =="]" and stack.pop()!="[": return False
                if p =="}" and stack.pop()!="{": return False
        return len(stack)==0
            
            
            