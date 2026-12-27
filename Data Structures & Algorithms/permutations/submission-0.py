class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        used = set()

        def dfs(curr):
            if len(curr) == len(nums):
                res.append(curr.copy())
                return

            for i in range(len(nums)):
                if nums[i] in used:
                    continue

                curr.append(nums[i])
                used.add(nums[i])

                dfs(curr)

                curr.pop()
                used.remove(nums[i])

        dfs([])
        return res