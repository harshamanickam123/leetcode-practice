class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for i,j in operations:
            a=d[i] # 0 it is the position where i=operations[i][0]
            nums[a]=j# 1 replace with j which is 3
            del d[i]# we have modify the array , so delete the modified value
            d[j]=a# and we now add the j value in the dic with indices
        return nums
