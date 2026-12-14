class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        source=set()
        dest=set()
        for start,end in paths:
            source.add(start)
            dest.add(end)
        for place in dest:
            if place not in source:
                return place        
