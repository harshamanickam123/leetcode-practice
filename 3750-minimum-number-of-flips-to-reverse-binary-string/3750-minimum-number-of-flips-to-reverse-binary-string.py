class Solution:
    def minimumFlips(self, n: int) -> int:
        s=bin(n)[2:]
        r=s[::-1]
        c=0
        if s==r:
            return 0
        for i in range(len(s)):
            if r[i]!=s[i]:
                c+=1
        return c
