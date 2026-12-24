class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        ans=0
        r=k #remaining
        ones=min(numOnes,k)
        ans=ones
        r-=ans
        zeros=min(numZeros,r)
        r-=zeros
        if r>0:
            neg=min(numNegOnes,r)
            r-=neg
            ans-=neg
        return ans