class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        nums.sort()
        def counter(limit):
            c=0
            l=0
            r=len(nums)-1
            while l<r:
                s=nums[l]+nums[r]
                if s<=limit:
                    c+=(r-l)
                    l+=1
                else:
                    r-=1
            
            return c
        return counter(upper)-counter(lower-1)