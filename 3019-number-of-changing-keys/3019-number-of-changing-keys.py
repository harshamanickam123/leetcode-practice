class Solution:
    def countKeyChanges(self, s: str) -> int:
        c=0
        for i in range(1,len(s)):
            if s[i-1].upper()!=s[i].upper() or s[i-1].lower()!=s[i].lower():
                c+=1
        return c