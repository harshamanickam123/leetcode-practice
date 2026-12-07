class Solution:
    def isHappy(self, n: int) -> bool:
        s=set()

        def rec(n):
            if n==1:
                return True
            if n in s:
                return False
            s.add(n)
            a=0
            while n>0:
                d=n%10
                a+=d**2
                n//=10
            return rec(a)
        return rec(n)