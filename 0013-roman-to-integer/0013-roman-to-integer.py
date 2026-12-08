class Solution:
    def romanToInt(self, s: str) -> int:
        L=['I','V','X','L','C','D','M']
        V=[1,5,10,50,100,500,1000]
        d={}
        for i in range(len(L)):
            d[L[i]]=V[i]
        i=0
        x=0
        while i<len(s):
            if (i+1)<len(s) and d[s[i]]<d[s[i+1]]:
                x+=d[s[i+1]]-d[s[i]]
                i+=2
            else:
                x+=d[s[i]]
                i+=1
        return x