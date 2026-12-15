class Solution:
    def bitwiseComplement(self, n: int) -> int:
        x=bin(n)[2:]
        a=list(x)
        for i in range(len(a)):
            if a[i]=='0':
                a[i]='1'
            elif a[i]=='1':
                a[i]='0'
        a1="".join(a)
        return int(a1,2)