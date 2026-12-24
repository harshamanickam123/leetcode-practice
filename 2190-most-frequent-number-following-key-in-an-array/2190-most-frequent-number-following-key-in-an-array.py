class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        d={}
        l=[]
        for i in range(1,len(nums)):
            if nums[i-1]==key:
                d[nums[i]]=d.get(nums[i],0)+1
        d=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        for key,value in d.items():
            l.append(key)
        return l[0]