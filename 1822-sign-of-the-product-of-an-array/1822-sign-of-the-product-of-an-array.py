class Solution:
    def arraySign(self, nums: list[int]) -> int:
        def sgfunc(x):
            if x>0:
                return 1
            elif x==0:
                return 0
            elif x<0:
                return -1
            
        d=1
        for i in nums:
            d*=i
        print(d)
        return sgfunc(d)