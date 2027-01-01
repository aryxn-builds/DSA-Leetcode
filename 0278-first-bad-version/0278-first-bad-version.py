class Solution:
    def firstBadVersion(self, n: int) -> int:
        res = 0
        for i in range(30, -1, -1):
            res |= 1 << i
            if res > n or isBadVersion(res):
                res ^= 1 << i

        return res + 1