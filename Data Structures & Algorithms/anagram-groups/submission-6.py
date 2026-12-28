from collections import defaultdict
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict = defaultdict(list)
        for s in strs:
            count = [0]*26
            for c in s:
                idx = ord(c) - ord('a')
                count[idx]+=1
            k = tuple(count)
            anagram_dict[k].append(s)
    
        #postprocess anagram dict in result
        return list(anagram_dict.values())