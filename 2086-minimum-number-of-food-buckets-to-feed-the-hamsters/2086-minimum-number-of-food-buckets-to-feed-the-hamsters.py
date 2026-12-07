class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n=len(hamsters)
        dp=[0]*n
        c=0
        for i in range(n):
            if hamsters[i]=='H':
                if i>0 and dp[i-1]==1:
                    continue
                elif i<n-1 and hamsters[i+1]=='.':
                    dp[i+1]=1
                    c+=1
                elif i>0 and hamsters[i-1]=='.':
                    dp[i-1]=1
                    c+=1
                
                else:
                    return -1
    
        return c
        