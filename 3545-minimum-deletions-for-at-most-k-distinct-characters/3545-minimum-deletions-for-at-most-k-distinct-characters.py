class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        v=0
        for i in s:
            d[i]=d.get(i,0)+1
        a=dict(sorted(d.items(),key=lambda x:x[1]))
        n=len(d)
        if len(d)<=k:
            return 0
        for i in a.values():
            v+=i
            n-=1
            if n==k:
                return v
