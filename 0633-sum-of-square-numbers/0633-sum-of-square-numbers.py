class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        l=0
        h=int(c**0.5)
        while l<=h:
            a=l*l
            b=h*h
            if a+b==c:
                return True
            elif a+b<c:
                l+=1
            elif a+b>c:
                h-=1 
        return False
