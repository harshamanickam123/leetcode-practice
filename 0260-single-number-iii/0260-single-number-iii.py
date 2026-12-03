class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        d={}
        l=[]
        for i in nums:
            a=d.get(i,0)+1
            d[i]=a
        for i,j in d.items():
            if j==1:
                l.append(i)
        return l