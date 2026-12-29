class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda b:b[1])
        arrow=0
        last=float("-inf")
        for bottom,top in points:
            if bottom>last:
                arrow+=1
                last=top
        return arrow
