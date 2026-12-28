

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # hash set and compare letter counts? 
        if len(s)!=len(t):
            return False
        #O(1) space because there are a constant number of 
        #ascii characters i guess LOL i didnt think about that at all
        sdict = {}
        tdict = {}
        for i in range(len(s)):
            sdict[s[i]] = sdict.get(s[i], 0) + 1
            tdict[t[i]] = tdict.get(t[i], 0) + 1
        return sdict == tdict

        
