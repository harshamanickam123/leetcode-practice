class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        n=len(arr)
        a=n/4
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]>a:
                return i