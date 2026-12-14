class Solution:
    def selfDividingNumbers(self, l: int, r: int) -> list[int]:
        l1=[]
        for i in range(l,r+1):
            n=i
            c=0
            while i>0:
                d=i%10
                if d==0 or n%d!=0:
                    break
                c+=1
                i//=10
            if c==len(str(n)):
                l1.append(n)
        return l1