class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]==1 and i%2==0:
                return i
        return -1
                