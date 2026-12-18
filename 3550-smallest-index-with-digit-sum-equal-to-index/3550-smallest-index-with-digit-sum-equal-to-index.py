class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        
        for i in range(len(nums)):
            s=0
            while nums[i]>0:
                d=nums[i]%10
                s+=d
                nums[i]//=10
            if i==s:
                return i
        else:
            return -1