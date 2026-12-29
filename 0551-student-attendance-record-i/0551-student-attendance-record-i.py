class Solution:
    def checkRecord(self, s: str) -> bool:
        d={}
        c=0
        for i in s:
            d[i]=d.get(i,0)+1
            if i=='L':
                c+=1
                if c==3:
                    return False
            else:
                c=0
            if d.get('A',0)>=2:
                return False
        return True