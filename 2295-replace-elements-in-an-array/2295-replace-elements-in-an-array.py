class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for i in range(len(operations)):
            if operations[i][0] in d:
                a=d[operations[i][0]]
                nums[a]=operations[i][1]
                d[operations[i][1]]=a
        return nums