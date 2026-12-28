class Solution:
    def isPalindrome(self, s: str) -> bool:
        start = 0
        end = len(s)-1
        while end-start >= 1:
            while not s[start].isalnum() and start < end : start += 1
            while not s[end].isalnum() and start < end : end -= 1
            if s[end].lower() != s[start].lower(): return False
            start += 1
            end -= 1
        return True

    def validPalindrome(self, s: str) -> bool:
        for i in range(len(s)):
            sprime = s[:i] + s[i+1:]
            if self.isPalindrome(sprime): return True
        return False
        

    
