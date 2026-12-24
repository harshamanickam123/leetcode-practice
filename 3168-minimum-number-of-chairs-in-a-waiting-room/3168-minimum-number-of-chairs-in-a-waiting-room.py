class Solution:
    def minimumChairs(self, s: str) -> int:
        l=0
        mx=0
        for i in s:
            if i=='E':
                l+=1
            elif i=='L':
                l-=1
            mx=max(mx,l)
        return mx