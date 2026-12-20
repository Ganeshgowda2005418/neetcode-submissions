class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=defaultdict(list)
        for char in strs:
            count=[0]*26
            for s in char:
               count[ord("a")-ord(s)]+=1
            res[tuple(count)].append(char)
        return list(res.values())