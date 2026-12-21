class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        mx=max(nums)
        mn=min(nums)
        for i in nums:
            if i!=mx and i!=mn:
                return i
        else:
            return -1