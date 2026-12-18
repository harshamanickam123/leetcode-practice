class Solution:
    def minimumFlips(self, n: int) -> int:
        s=bin(n)[2:]
        print(s)
        r=s[::-1]
        print(r)
        c=0
        for i in range(len(s)):
            if r[i]!=s[i]:
                c+=1
        return c
