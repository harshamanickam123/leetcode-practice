class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        dp=[[0]*len(matrix) for i in range(len(matrix))]
        for i in range(len(matrix)):
            for j in range(len(matrix)):
                if i==0:
                    dp[i][j]=matrix[i][j]
                else:
                    if j==0:
                        dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j+1])
                    elif j==len(matrix)-1:
                        dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j-1])
                    else:
                        dp[i][j]=matrix[i][j]+min(dp[i-1][j-1],dp[i-1][j],dp[i-1][j+1])
        print(dp)
        return min(dp[len(matrix)-1])