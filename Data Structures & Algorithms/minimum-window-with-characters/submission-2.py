class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #turn t into a freqdict
        #turn s into a freqdict
        #if t not in s, skip
        #otherwise, t is in s
        #some sliding window bs
        tmap = {}
        for c in t: tmap[c]=tmap.get(c,0)+1

        l = 0
        has,need = 0, len(tmap)
        start, sublen, submap = -1, len(s)+1, {}
        for r in range(len(s)):
            sr = s[r]
            if sr in tmap: 
                submap[sr]=submap.get(sr,0)+1
                if submap[sr] == tmap[sr]:
                    has+=1
            while has==need:
                le = r-l+1
                if le < sublen:
                    start, sublen = l, le
                sl = s[l]
                if sl in submap: 
                    submap[sl]-=1
                    if submap[sl] < tmap[sl]: has -= 1
                    if submap[sl]==0: submap.pop(sl)
                l+=1
        if sublen==len(s)+1: return ""
        return s[start:(start+sublen)]