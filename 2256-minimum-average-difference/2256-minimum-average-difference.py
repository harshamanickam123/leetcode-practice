class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        m=float('inf')
        t=sum(nums)
        l=0
        for i in range(len(nums)):
            l+=nums[i]
            r=t-l
            avglf=l//(i+1)
            if len(nums)-i-1>0:
                avgrf=r//(len(nums)-i-1)
            else:
                avgrf=0
            diff=abs(avglf-avgrf)
            if diff<m:
                m=diff
                ans=i
        return ans