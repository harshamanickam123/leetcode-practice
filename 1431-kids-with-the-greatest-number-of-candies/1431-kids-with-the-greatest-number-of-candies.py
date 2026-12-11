class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        n=len(candies)
        dp=[False]*n
        m=max(candies)
        for i in range(n):
            a=candies[i]+extraCandies
            if a>=m:
                dp[i]=True
        return dp