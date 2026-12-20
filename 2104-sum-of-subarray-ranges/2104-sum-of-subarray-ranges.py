class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        s=0
        for i in range(len(nums)):
            mx=mn=nums[i]
            for j in range(i,len(nums)):
                mx=max(mx,nums[j])
                mn=min(mn,nums[j])
                s+=mx-mn
        return s