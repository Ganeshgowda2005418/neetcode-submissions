from collections import Counter
import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:
        count = Counter(s)
        minheap = []

        for i, val in count.items():
            heapq.heappush(minheap, [-val, i])

        res = []
        prev = None

        while minheap:
            v, i = heapq.heappop(minheap)
            res.append(i)
            v += 1

            if prev:
                prev_f, prev_char = prev
                heapq.heappush(minheap, [prev_f, prev_char])

            prev = (v, i) if v < 0 else None

        if len(res) != len(s):
            return ""

        return "".join(res)