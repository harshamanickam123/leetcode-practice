class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        r=0
        n=len(arr)
        for i,a in enumerate(arr):
            r+=((i+1)*(n-i)+1)//2*a
        return r