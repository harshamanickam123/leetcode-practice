class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        a=[]
        c=0
        for i in range(len(arr)):
            for j in range(i+1,len(arr)+1):
                a.append(arr[i:j])
        for i in a:
            if len(i)%2!=0:
                v=sum(i)
                c+=v
        return c