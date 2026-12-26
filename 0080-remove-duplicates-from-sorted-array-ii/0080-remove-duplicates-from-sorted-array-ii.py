class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k=2 #bcz at most 2 values only
        for i in range(2,len(nums)): # start from 2 bcz we can have 2 value previously which is already sorted in ascending nly
            if nums[i]!=nums[k-2]: #current element check with first element:
                nums[k]=nums[i]#we set that value to k index eg: nums[i] = 2 and nums[k-2]=1 means we set nums[2]=nums[i] which is aslo true (basically we just inplace answer)
                k+=1 #increase k by1
        return min(k,len(nums))
        #we return minimum value if k value is minimum after all the process , it will return else length of nums is minimum means it will return