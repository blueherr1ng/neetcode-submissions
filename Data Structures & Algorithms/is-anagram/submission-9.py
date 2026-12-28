#counter solution
# from collections import Counter
# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         return Counter(s) == Counter(t)
        
#freqdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #revisiting for practice
        n = len(s)
        if n!=len(t): return False
        d1, d2 = {},{}
        for i in range(n):
            d1[s[i]] = d1.get(s[i],0)+1
            d2[t[i]] = d2.get(t[i],0)+1
        return d1==d2


