class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            m=i
            l=sum(nums[:m])
            r=sum(nums[m+1:])
            if m==0:
                l=0
                if l==r:
                    return m
            elif m==len(nums)-1:
                r=0
                if l==r:
                    return m
            elif l==r:
                    return m
        else:
            return -1