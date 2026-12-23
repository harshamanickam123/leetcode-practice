class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        c=0 #Consecutive zeros count panna.
        ans=0 #Total subarrays count store panna.
        for i in range(len(nums)):
            if nums[i]==0: #Current element zero-va nu check panna.
                c+=1 #Consecutive zeros count increase panna (if antha value zero va iruntha atha increase panni atha ans kuda add pannuvom becuase for eg, [0,0,0] means [0],[0,0],[0,0,0] can be formed , so for each value first one we can have only one zero , next we can have two zer nd one zero in two array and same way)
                ans+=c #Current zero-la end aagura new subarrays-ah answer-la add panna
            else:
                c=0 #Consecutive zero count-ah reset panna
        return ans