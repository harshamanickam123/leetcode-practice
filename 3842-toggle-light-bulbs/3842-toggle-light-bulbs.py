class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        l=[]
        for i in bulbs:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]%2!=0:
                l.append(i)
        l.sort()
        return l