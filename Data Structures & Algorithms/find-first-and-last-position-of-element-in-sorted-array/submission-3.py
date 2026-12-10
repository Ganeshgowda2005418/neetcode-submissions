class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        res=[-1,-1]
        for i in range(len(nums)):
            if nums[i]==target:
                if res[0]==-1:
                    res[0],res[1]=i,i
                else:
                    res[1]=i
        return res