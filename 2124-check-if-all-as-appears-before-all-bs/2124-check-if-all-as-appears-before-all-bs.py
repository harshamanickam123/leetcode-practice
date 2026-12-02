class Solution:
    def checkString(self, s: str) -> bool:
        for i in range(len(s)-1,0,-1):
            if s[i]=='a':
                if s[i-1]=='b':
                    return False
        else:
            return True