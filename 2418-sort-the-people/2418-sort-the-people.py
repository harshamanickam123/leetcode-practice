class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        d={}
        for i in range(len(names)):
            d[heights[i]]=names[i]
        a=sorted(d.keys(),reverse=True)
        x=[]
        for i in a:
            x.append(d[i])
        return x