class Solution:
    def countHomogenous(self, s: str) -> int:
        c=1
        ans=1
        n=len(s)
        for i in range(1,n):
            if s[i]==s[i-1]:
                c+=1
            else:
                c=1
            ans+=c
            print(ans)
        return ans %(10**9+7)
            