class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        a1=[0]*len(nums)
        i=0
        j=1
        for n in nums:
            if n>0:
                a1[i]=n
                i+=2
            else:
                a1[j]=n
                j+=2
        return a1