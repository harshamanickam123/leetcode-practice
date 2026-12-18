class Solution:
    def smallestEqual(self, nums: list[int]) -> int:
        m=float('inf')
        for i in range(len(nums)):
            if i%10==nums[i]:
                return i
        return -1