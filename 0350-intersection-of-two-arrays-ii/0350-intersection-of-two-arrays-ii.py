from collections import Counter
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        a=Counter(nums1)
        r=[]
        for i in nums2:
            if a[i]>0:
                r.append(i)
                a[i]-=1
        return r