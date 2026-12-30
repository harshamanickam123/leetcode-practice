class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        d1={}
        d2={}
        l=[]
        for i in s1.split():
            d1[i]=d1.get(i,0)+1
        for i in s2.split():
            d2[i]=d2.get(i,0)+1
        for i in d1:
            if d1[i]==1 and i not in s2.split():
                l.append(i)
        for i in d2:
            if d2[i]==1 and i not in s1.split():
                l.append(i)
        return l
