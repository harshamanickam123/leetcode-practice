class Solution:
    def numberOfMatches(self, n: int) -> int:
        s=0
        while n>1:
            d=n//2
            s+=d
            n-=d
        return s
        