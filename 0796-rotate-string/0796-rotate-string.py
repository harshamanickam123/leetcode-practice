class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        n=len(s)
        for i in range(n):
            a=s[i:]+s[:i]
            if goal==a:
                return True
        else:
            return False