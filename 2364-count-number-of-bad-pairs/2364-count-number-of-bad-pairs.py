class Solution:
    def countBadPairs(self, nums: list[int]) -> int:
        d={}
        g=0
        for i in range(len(nums)):
            k=i-nums[i]
            g+=d.get(k,0)
            d[k]=d.get(k,0)+1
            t=((len(nums))*(len(nums)-1))//2
        return t-g