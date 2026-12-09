class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n%2==0:
            if n%n==0:
                return n
        else:
            a=n*2
            if a%2==0 and a%n==0:
                return a