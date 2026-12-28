class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #must iterate thru all strings
        #hence i need a `for s in strs` loop somewhere

        #since counter cant be hashed, use a letter freq map
        def get_key(string):
            count = [0]*26
            for c in string:
                idx = ord(c) - ord('a')
                count[idx]+=1
            return tuple(count)


        #use a dict to build solution during iteration
        anagram_dict = {}
        for s in strs:
            skey = get_key(s)
            if skey in anagram_dict:
                anagram_dict[skey].append(s)
            else:
                anagram_dict[skey] = [s]
    
        #postprocess anagram dict
        result = list(anagram_dict.values())
        return result
            
#can probably optimize with dicts? counter? first solution!