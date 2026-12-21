class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        mx=0
        
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                b=nums[i:j+1]
                m=sum(b)
                f=True
                for k in range(len(b)-1):
                    if b[k]>=b[k+1]:
                        f=False
                        break
                if f:
                    mx=max(mx,m)
        return mx