class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        d={}
        c=0
        for i in nums:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        m=float('inf')
        mfreq=0
        for i in d:
            if i%2==0:
                if d[i]>mfreq:
                    mfreq=d[i]
                    m=i
                elif d[i]==mfreq:
                    m=min(m,i)
        return m if m!=float('inf') else -1
        