class Solution:
    def frequencySort(self, s: str) -> str:
        l=[]
        m=defaultdict(list)
        for c in s:
            m[c]=1+(m.get(c,0))
        minheap=[]
        for v,n in m.items():
            heapq.heappush(minheap,[-n,v])
            
        for _ in range(len(minheap)):
            k,v=heapq.heappop(minheap)
            for _ in range(abs(k)):
                l.append(v)
                k-=1
        return "".join(l)
            