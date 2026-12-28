class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #slide window
        #replace k with most common letter
        #how to slide? 
        l= 0
        charfreq={}
        maxlen = 0
        maxf = 0
        for r in range(len(s)):
            charfreq[s[r]] = 1+charfreq.get(s[r],0)
            maxf = max(maxf, charfreq[s[r]])
            if r-l+1 - maxf > k:
                charfreq[s[l]] -= 1
                l+=1
            maxlen = max(maxlen, r-l+1)
        return maxlen

