class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        n=len(arr)
        a=n/4
        for i in [n//4,n//2,3*n//4]:
            c=arr.count(arr[i])
            if c>a:
                return arr[i]