class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        d={}
        m=float('inf')
        while n>0:
            dig=n%10
            d[dig]=d.get(dig,0)+1
            n//=10
        for i in d:
            if d[i]<m:
                m=d[i]
                ans=i
            elif m==d[i]:
                ans=min(ans,i)
        return ans