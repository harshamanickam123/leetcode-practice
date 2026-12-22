class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        d={}
        for i in s:
            if i.isdigit():
                l.append(i)
        for i in l:
            d[i]=d.get(i,0)+1
        v=list(sorted(d.keys(),reverse=True))
        print(v)
        if len(v)<2:
            return -1
        else:
            return int(v[1])