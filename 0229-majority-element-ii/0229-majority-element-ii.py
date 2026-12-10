class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n=len(nums)
        a=n//3
        d={}
        l=[]
        for i in nums:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]>a:
                l.append(i)
        return l