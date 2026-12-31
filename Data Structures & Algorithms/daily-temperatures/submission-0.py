from collections import deque
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = deque()
        for i, t in enumerate(temperatures):
            while len(stack) > 0 and t > stack[-1][0]:
                tmp, idx = stack.pop()
                res[idx]=i-idx
            stack.append([t,i])
        return res
      

