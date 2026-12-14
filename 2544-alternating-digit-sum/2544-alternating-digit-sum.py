class Solution:
    def alternateDigitSum(self, n: int) -> int:
        a=0#answer
        s=1#sign
        while n>0:
            d=n%10
            a+=s*d
            s=s*-1
            n//=10
        return a*s*-1