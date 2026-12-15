class Solution:
    def findComplement(self, num: int) -> int:
        x=bin(num)[2:]
        ans="".join('1' if i=='0' else '0' for i in x)
        return int(ans,2)