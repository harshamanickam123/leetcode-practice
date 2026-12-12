class Solution:
    def smallestNumber(self, n: int) -> int:
        for i in range(n,10000):
            a=bin(i)[2:]
            if a.count('1')==len(a):
                return i