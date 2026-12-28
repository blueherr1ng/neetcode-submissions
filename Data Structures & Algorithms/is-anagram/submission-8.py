from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #revisiting for practice
        return Counter(s) == Counter(t)
        

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         #revisiting for practice
#         if len(s)!=len(t): return False
