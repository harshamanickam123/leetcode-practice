class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        c=0
        v=0
        i=0
        j=1
        while i<len(nums) and j<len(nums):
            if nums[i]<nums[j]:
                c+=1
                i+=1
                j+=1
            elif nums[i]>nums[j]:
                v+=1
                i+=1
                j+=1
            else:
                i+=1
                j+=1
        if c>0 and v>0:
            return False
        else:
            return True