class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        count=defaultdict(list)
        for char in words:
            for c in char:
                count[c]=1+count.get(c,0)
        for n in count.values():
            if n%len(words)!=0:
                return False
        return True