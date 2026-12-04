class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        j=len(s)-1
        f=True
        while i<=j:
            if s[i]==s[j]:
                f=True
                return i
            else:
                f=False
                i+=1
                j-=1
        if not f:
            return -1