class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        a1=[]
        a2=[]
        l=[]
        for i in nums:
            if i>0:
                a1.append(i)
            else:
                a2.append(i)
        for i in range(len(a1)):
            l.append(a1[i])
            l.append(a2[i])
        return l