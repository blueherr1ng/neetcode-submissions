class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p1, p2, res = 0,0,""
        l1, l2 = len(word1),len(word2)
        while p1 < l1 or p2 < l2:
            if p1<l1:
                res+=word1[p1]
                p1+=1
            if p2<l2:
                res+=word2[p2]
                p2+=1
        return res