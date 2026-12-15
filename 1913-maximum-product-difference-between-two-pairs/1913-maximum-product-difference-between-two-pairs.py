class Solution:
    def maxProductDifference(self, n: List[int]) -> int:
        n.sort()
        return abs((n[0])*(n[1])-(n[len(n)-2])*(n[len(n)-1]))