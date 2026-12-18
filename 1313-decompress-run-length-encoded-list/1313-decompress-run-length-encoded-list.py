class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        r=[]
        for i in range(0,len(nums),2):
            f=nums[i]
            v=nums[i+1]
            r.extend([v]*f)
        return r