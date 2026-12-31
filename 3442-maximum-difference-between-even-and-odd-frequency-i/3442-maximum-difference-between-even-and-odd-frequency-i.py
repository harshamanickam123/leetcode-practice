class Solution:
    def maxDifference(self, s: str) -> int:
        a1=0
        a2=float('inf')
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]%2!=0:
                a1=max(a1,d[i])
            else:
                a2=min(a2,d[i])
        print(d)
        return a1-a2