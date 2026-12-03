class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            a=d.get(i,0)+1
            d[i]=a
        for i,j in d.items():
            if j==1:
                return i