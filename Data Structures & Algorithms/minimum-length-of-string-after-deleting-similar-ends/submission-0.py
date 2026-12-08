class Solution:
    def minimumLength(self, s: str) -> int:
        l, r = 0, len(s) - 1
        while l < r and s[l] == s[r]:
            tem = s[r]
            while l<=r and s[l] == tem:
                l += 1
            while l<=r and s[r] == tem:
                r -= 1
        return r - l + 1
