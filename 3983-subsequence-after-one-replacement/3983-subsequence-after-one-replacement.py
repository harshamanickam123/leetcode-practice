class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s)>len(t):
            return False
        i=0
        j=0
        for n in t:
            if j<len(s) and s[j]==n:
                j+=1
           
            if i<len(s):
                j=max(j,i+1)
            if i<len(s) and s[i]==n:
                i+=1
        return j==len(s)
        