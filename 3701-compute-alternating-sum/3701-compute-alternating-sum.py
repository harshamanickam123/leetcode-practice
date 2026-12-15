class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        s,v=0,0
        for i in range(len(nums)):
            if i%2==0:
                s+=nums[i]
            else:
                v+=nums[i]
        return s-v