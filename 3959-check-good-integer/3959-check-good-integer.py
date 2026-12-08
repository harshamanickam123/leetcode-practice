class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        s=0
        sq=0
        while n>0:
            d=n%10
            s+=d
            sq+=d**2
            n//=10
        if sq-s>=50:
            return True
        else:
            return False