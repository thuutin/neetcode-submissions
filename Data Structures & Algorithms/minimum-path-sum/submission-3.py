class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        dp = [[float("inf")] * len(grid[0]) for i in range(len(grid))]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if i - 1 >= 0:
                    dp[i][j] = min(dp[i][j], dp[i - 1][j] + grid[i][j])
                if j - 1 >= 0:
                    dp[i][j] = min(dp[i][j], dp[i][j - 1] + grid[i][j])
                if i - 1 < 0 and j - 1 < 0:
                    dp[i][j] = grid[0][0]
        return dp[-1][-1]