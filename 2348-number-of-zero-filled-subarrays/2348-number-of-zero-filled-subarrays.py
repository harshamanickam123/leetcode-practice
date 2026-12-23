class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        c=0
        ans=0
        for i in range(len(nums)):
            if nums[i]==0:
                c+=1
                ans+=c
            else:
                c=0
        return ans