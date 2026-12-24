class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        d1={}
        c=0
        for i in range(len(t)):
            d1[t[i]]=i
        for i in range(len(s)):
            c+=abs(i-d1[s[i]])
        return c