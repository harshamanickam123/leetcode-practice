class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        n=len(s)
        l=[]
        for i in range(n):
            a=s[i:]+s[:i]
            l.append(a)
        if goal in l:
            return True
        else:
            return False