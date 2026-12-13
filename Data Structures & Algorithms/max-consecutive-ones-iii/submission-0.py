class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left=0
        count=0
        zero=0
        for right in range(len(nums)):
            if nums[right]==0:
                zero+=1
            while zero>k:
                if nums[left]==0:
                    zero-=1
                left+=1
            count=max(right-left+1,count)
        return count