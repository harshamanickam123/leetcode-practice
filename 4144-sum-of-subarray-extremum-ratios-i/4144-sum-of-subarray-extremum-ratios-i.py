class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        s=0
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                a=nums[i:j+1]
                mn=min(a)
                mx=max(a)
                s+=mx/mn
        return s