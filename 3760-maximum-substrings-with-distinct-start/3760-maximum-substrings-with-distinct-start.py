class Solution:
    def maxDistinct(self, s: str) -> int:
        d=set(s)
        return len(d)