class Solution:
    def countKConstraintSubstrings(self, s: str, k: int) -> int:
        c=0
        for i in range(len(s)):
            for j in range(i,len(s)):
                a=s[i:j+1]
                if a.count('1')<=k or a.count('0')<=k:
                    c+=1
        return c