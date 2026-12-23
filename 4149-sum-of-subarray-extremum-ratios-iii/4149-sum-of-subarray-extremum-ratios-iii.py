class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        s=0 # to store the sum
        c=1 #declare as 1 , because that current value is also length of 1 right
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]: #checking if the previous value equal to current value if so , then it increase the count 
                c+=1
            else:
                s+=(c*(c+1))//2 #then it will calculate the formula (n*(n+1)//2) to calculate the number of subarrays and add that with the sum 
                c=1 #After calculating the contribution, we reset cnt = 1 because the new group starts with the current element.
        s+=(c*(c+1)//2) #we use this line , to add the last group also , because after the previous group finish , it reset c=1 and the loop also finished but we have not calculated the contribution, After the loop, we add the last group because no next element comes to trigger the `else` block.
        return s