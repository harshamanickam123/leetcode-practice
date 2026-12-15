class Solution:
    def minSteps(self, s: str, t: str) -> int:
        d1={}
        d2={}
        c=0
        for i in s:
            d1[i]=d1.get(i,0)+1
        for i in t:
            d2[i]=d2.get(i,0)+1
        for i in d1:
            c+=max(0,d1[i]-d2.get(i,0))
        for i in d2:
            c+=max(0,d2[i]-d1.get(i,0))
        return c