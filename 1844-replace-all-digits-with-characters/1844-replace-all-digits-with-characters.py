class Solution:
    def replaceDigits(self, s: str) -> str:
        v=list(s)
        for i in range(len(s)):
            if s[i].isdigit():
                x=ord(s[i-1])
                a=s[i]
                b=int(x)+int(a)
                c=chr(b)
                v[i]=c
        return "".join(v)