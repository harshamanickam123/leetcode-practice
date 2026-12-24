class Solution:
    def rangeSum(self, nums: list[int], n: int, left: int, right: int) -> int:
        '''s=0
        l=[]
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                l.append(sum(nums[i:j+1]))
        l.sort()
        a=sum(l[left-1:right])
        return a'''
        l=[]
        for i in range(len(nums)):
            s=0
            for j in range(i,len(nums)):
                s+=nums[j]
                l.append(s)
        l.sort()
        a=sum(l[left-1:right])
        return a % ((10**9)+7)