class Solution:
    def earliestTime(self, tasks: List[List[int]]) -> int:
        m=float('inf')
        for i,j in tasks:
            a=i+j
            m=min(m,a)
        return m