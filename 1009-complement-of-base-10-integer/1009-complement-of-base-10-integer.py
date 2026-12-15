class Solution:
    def bitwiseComplement(self, n: int) -> int:
        x=bin(n)[2:]
        a="".join('1' if i=='0' else '0' for i in x)
        return int(a,2)
