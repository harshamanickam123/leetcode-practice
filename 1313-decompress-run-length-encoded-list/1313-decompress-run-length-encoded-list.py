class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        ind=[]
        val=[]
        value=[]
        for i in range(len(nums)):
            if i%2==0:
                ind.append(nums[i])
            else:
                val.append(nums[i])

        for i in range(len(ind)):
            for j in range(ind[i]):
                value.append(val[i])
        return value