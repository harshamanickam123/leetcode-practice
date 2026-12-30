class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        l=[]
        for i in arr:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]==1:
                l.append(i)
        if len(l)<k:
            return ""
        else:
            return l[k-1]