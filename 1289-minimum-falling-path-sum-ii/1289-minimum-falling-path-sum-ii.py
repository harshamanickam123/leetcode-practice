class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        n=len(grid)
        dp=[[0]*n for i in range(n)]
        for i in range(n):
            for j in range(n):
                if i==0:
                    dp[i][j]=grid[i][j]
                else:
                    x=min(dp[i-1][k] for k in range(n) if k!=j)
                    dp[i][j]=grid[i][j]+x
        return min(dp[n-1])