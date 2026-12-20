class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        d={}
        c=0
        for i in arr:
            d[i]=d.get(i,0)+1
        a=set(d.values())
        if len(a)==len(d):
            return True
        else:
            return False