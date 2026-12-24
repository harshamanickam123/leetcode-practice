class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        d1={}
        d2={}
        c=0
        for i in range(len(s)):
            d1[s[i]]=i
        for i in range(len(t)):
            d2[t[i]]=i
        for i in s:
            a=d1[i]
            b=d2[i]
            c+=abs(a-b)
        return c