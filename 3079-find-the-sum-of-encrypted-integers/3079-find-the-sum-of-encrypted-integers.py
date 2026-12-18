class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        def encrypt(x):
            m=max(x)
            a=[m]*len(x)
            v="".join(a)
            return int(v)
        s=0
        for i in nums:
            x=str(i)
            s+=encrypt(x)
        return s