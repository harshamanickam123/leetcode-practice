class Solution:
    def countWords(self, w1: list[str], w2: list[str]) -> int:
        d1={}
        d2={}
        l1=[]
        l2=[]
        for i in w1:
            d1[i]=d1.get(i,0)+1
        for i in w2:
            d2[i]=d2.get(i,0)+1
        for i in d1:
            if d1[i]==1 and (i in w2 and d2[i]==1):
                l1.append(i)
        for i in d2:
            if d2[i]==1 and (i in w1 and d1[i]==1): 
                l2.append(i)
        if len(l1)==len(l2):
            return len(l1)
        else:
            return 0
        