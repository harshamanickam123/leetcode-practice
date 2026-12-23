class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        mx=nums[0]
        curr=0
        n=len(nums)
        for i in range(n):
            if curr>=0:
                curr+=nums[i]
               
            else:
                curr=nums[i]
            mx=max(mx,curr)
        return mx