class Solution:
    def convertToTitle(self, n: int) -> str:
        c=""
        while n>0:
            n=n-1
            x=n%26
            c+=chr(ord('A')+x)
            n//=26
        rev=c[::-1]
        return rev