class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        m=0
        l=0
        h=len(nums)-1
        while l<h:
            m=(l+h)//2
            if nums[m]<nums[m+1]:
                l=m+1
            else:
                h=m
        return h