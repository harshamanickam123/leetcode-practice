class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        l=0
        h=len(nums)
        m=(l+h)//2
        if nums.count(nums[m])==1:
            return True
        else:
            return False