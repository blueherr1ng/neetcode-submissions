class Solution:
    #encode to [length] [string] into 1 string :) 
    def encode(self, strs: List[str]) -> str:
        encoding = ""
        for s in strs:
            encoding += str(len(s)) + "#" + s
        return encoding
    def decode(self, s: str) -> List[str]:
        decoding = []
        i = 0 #index
        while i < len(s):
            strlen = ""
            while s[i]!="#":
                strlen+=s[i]
                i+=1
            i+=1
            decoding.append(s[i:i+int(strlen)])
            i+=int(strlen)
        return decoding

        
    #sample
    #0 1 2 3 4 5 6 7
    #2 h i 4 t w i n 

