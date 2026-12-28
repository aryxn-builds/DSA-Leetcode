
class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        dp = {}

        def dfs(r, c):
            if (r < 0 or r >= rows or
                c < 0 or c >= cols):
                return 0

            if (r, c) in dp:
                return dp[(r, c)]

            res = 1

            if r + 1 < rows and matrix[r+1][c] > matrix[r][c]:
                res = max(res, 1 + dfs(r+1, c))

            if r - 1 >= 0 and matrix[r-1][c] > matrix[r][c]:
                res = max(res, 1 + dfs(r-1, c))

            if c + 1 < cols and matrix[r][c+1] > matrix[r][c]:
                res = max(res, 1 + dfs(r, c+1))

            if c - 1 >= 0 and matrix[r][c-1] > matrix[r][c]:
                res = max(res, 1 + dfs(r, c-1))

            dp[(r, c)] = res
            return res

        ans = 0

        for r in range(rows):
            for c in range(cols):
                ans = max(ans, dfs(r, c))

        return ans
