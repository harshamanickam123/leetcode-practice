class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        c=0
        if len(nums)==1: #checks that length of nums ==1 means we can normally return 1 right 
            return 1
        for i in range(1,len(nums)-1): # to find the middle value , it wonot check the first and last value 
            p=nums[i-1]
            af=nums[i+1]
            s=(p+af)/2 #use only integer division not floor division `//` removes the decimal value, so replace the average comparison with `if nums[i] * 2 >= p + af:`.
            if nums[i]>=s:
                c+=1
        if nums[0]>=nums[1]: # checks first value
            c+=1
        if nums[-1]>=nums[-2]: # checks last value
            c+=1
        return c