class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        n=len(arr)
        a=n/4
        for i in arr:
            c=arr.count(i)
            if c>a:
                return i