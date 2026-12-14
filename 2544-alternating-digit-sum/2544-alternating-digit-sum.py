class Solution:
    def alternateDigitSum(self, n: int) -> int:
        a=str(n)
        v=0
        for i in range(len(a)):
            if i%2==0:
                v+=int(a[i])
            else:
                v-=int(a[i])
        return v