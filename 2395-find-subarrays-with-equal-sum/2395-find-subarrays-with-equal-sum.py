class Solution:
    def findSubarrays(self, nums: list[int]) -> bool:
        d={}
        l=[]
        for i in range(len(nums)):
            for j in range(1,len(nums)):
                if len(nums[i:j+1])==2 :
                    a=sum(nums[i:j+1])
                    l.append(a)
        for i in l:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]>=2:
                return True
        return False
