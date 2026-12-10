class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        l=[]
        for i in nums:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        for i,j in d.items():
            l.append(i)
        return l[:k]