class Solution:
    def findGCD(self, nums: list[int]) -> int:
        m=min(nums)
        v=max(nums)
        c=math.gcd(m,v)
        return c