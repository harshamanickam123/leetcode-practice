class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        c=set.intersection(*map(set,edges))
        for i in c:
            return i