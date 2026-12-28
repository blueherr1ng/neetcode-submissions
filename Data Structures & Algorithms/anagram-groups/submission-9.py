class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        adict = {}
        for s in strs:
            k = tuple(sorted(s))
            if k in adict:
                adict[k].append(s)
            else:
                adict[k] = [s]
        return list(adict.values())        
        