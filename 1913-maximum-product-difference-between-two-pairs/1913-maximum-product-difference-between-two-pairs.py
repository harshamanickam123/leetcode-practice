class Solution:
    def maxProductDifference(self, n: List[int]) -> int:
        n.sort()
        a=(n[0])*(n[1])
        b=(n[len(n)-2])*(n[len(n)-1])
        return abs(a-b)