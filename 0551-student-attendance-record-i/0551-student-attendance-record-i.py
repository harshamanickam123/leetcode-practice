class Solution:
    def checkRecord(self, s: str) -> bool:
        d={}
        a=c=0
        for i in s:
            if i=='A':
                a+=1
            if i=='L':
                c+=1
            else:
                c=0
            if a>=2 or c>=3:
                return False
        return True