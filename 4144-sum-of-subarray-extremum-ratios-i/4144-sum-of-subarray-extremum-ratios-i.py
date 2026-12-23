class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        s=0.0
        for i in range(len(nums)):
            mn=mx=nums[i]
            for j in range(i,len(nums)):
                mn=min(mn,nums[j])
                mx=max(mx,nums[j])
                s+=mx/mn
        return s