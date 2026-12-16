class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        res=0
        left=0
        hashmap=defaultdict(int)
        for right in range(len(nums)):
            hashmap[nums[right]]+=1
            while hashmap[nums[right]]>k:
                hashmap[nums[left]]-=1
                left+=1
            res=max(res,right-left+1)
        return res       
