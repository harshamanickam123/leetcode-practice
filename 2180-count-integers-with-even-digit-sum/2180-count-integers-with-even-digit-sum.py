class Solution:
    def countEven(self, n: int) -> int:
        c=0
        for i in range(1,n+1):
            s=0
            while i>0:
                d=i%10
                s+=d
                i//=10
            if s%2==0:
                c+=1   
        return c