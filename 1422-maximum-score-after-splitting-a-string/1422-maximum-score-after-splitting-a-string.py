class Solution:
    def maxScore(self, s: str) -> int:
        mx=0
        a=str(s)
        i=0
        j=0
        while i<len(a)and j<len(a)-1:
            l=a[i:j+1]
            r=a[j+1:len(a)]
            z=l.count('0')
            one=r.count('1')
            s=z+one
            mx=max(mx,s)
            j+=1
        return mx