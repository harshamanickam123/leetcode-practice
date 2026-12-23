class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        mx=nums[0]# Stores the maximum subarray sum found so far.
        curr=0 # Stores the current subarray sum.
        n=len(nums)# Stores the total number of elements.
        for i in range(n): # Visits every element in the array
            if curr>=0: # Checks whether the previous sum is non-negative.
                curr+=nums[i] # Extends the existing subarray (adds the current value to that variable)
            else:
                curr=nums[i] # Discards the negative sum and starts fresh (resetting again)
            mx=max(mx,curr) # Updates the maximum sum found so far(it should be outside of if and else then only the value will be executed crtly)
        return mx