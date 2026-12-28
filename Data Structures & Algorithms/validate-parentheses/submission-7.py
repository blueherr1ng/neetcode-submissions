class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == "(" or c == "[" or c=="{":
                stack.append(c)
            else:
                if len(stack)==0: return False 
                last = stack.pop(-1)
                bad = (last == "(" and c != ")" ) or (last =="[" and c != "]") or (last == "{" and c != "}")
                if bad: return False
        return len(stack)==0