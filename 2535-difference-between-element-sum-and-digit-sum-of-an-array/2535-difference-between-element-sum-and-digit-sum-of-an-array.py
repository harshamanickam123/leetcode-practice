class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        t=0
        d=0
        for i in nums:
            t+=i
        
        for i in nums:
            for j in str(i):
                d+=int(j)
        return t-d