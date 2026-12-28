class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #solution for this is like interval sum
        #where you have +1 -1 and hope for 0 at 
        #the end
        if len(s) != len(t):
            return False
        lettersdict = {}
        for i in range(len(s)):
            lettersdict[s[i]] = lettersdict.get(s[i],0) +1
            lettersdict[t[i]] = lettersdict.get(t[i],0) -1
        for v in lettersdict.values():
            if v!=0:
                return False
        return True
        