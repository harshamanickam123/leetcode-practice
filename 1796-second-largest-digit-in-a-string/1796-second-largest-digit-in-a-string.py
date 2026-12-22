class Solution:
    def secondHighest(self, s: str) -> int:
        f=sc=-1
        d={}
        for i in s:
            if i.isdigit():
                n=int(i)
                if n>f:
                    sc=f
                    f=n
                elif n<f and n>sc:
                    sc=n
        return sc