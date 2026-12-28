class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #must iterate thru all strings
        #hence i need a `for s in strs` loop somewhere

        #use a dict to build solution during iteration
        anagram_dict = {}
        for s in strs:
            count = [0]*26
            for c in s:
                idx = ord(c) - ord('a')
                count[idx]+=1
            k = tuple(count)
            if k in anagram_dict:
                anagram_dict[k].append(s)
            else:
                anagram_dict[k] = [s]
    
        #postprocess anagram dict
        result = list(anagram_dict.values())
        return result