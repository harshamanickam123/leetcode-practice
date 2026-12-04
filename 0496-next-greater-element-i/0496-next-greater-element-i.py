class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        s=[]
        d={}
        for i in nums2:
            while s and i>s[-1]:
                a=s.pop()
                d[a]=i
            s.append(i)
        for i in s:
            d[i]=-1
        ans=[]
        for i in nums1:
            ans.append(d[i])
        return ans