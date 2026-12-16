class Solution:
    def longestSubarray(self, a: List[int]) -> int:
        n = len(a)
        ans, prev, s = 1, 0, 0
        for i in range(1, n + 1):
            if i == n or a[i] < a[i - 1]:
                ln = i - s
                ans = max(ans, ln)
                if prev > 0:
                    e = s - 1
                    ans = max(ans, prev + 1, ln + 1)
                    if prev == 1 or ln == 1 or a[e - 1] <= a[s] or a[e] <= a[s + 1]:
                        ans = max(ans, prev + ln)
                prev = ln
                s = i
        return ans