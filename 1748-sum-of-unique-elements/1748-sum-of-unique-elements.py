class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        d={}
        c=0
        for i in nums:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]==1:
                c+=i
        return c