class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        ans=0  # Stores the maximum sum we have collected so far
        r=k #remaining (Stores how many more items we need to select)
        ones=min(numOnes,k) # Selects as many 1s as possible because 1 gives the highest value.
        ans=ones # Adds the contribution of selected 1s to our answer
        r-=ans  # Reduces the remaining items because we have selected these 1s
        zeros=min(numZeros,r)  # Selects available 0s, but never more than the remaining items needed

        r-=zeros # Reduces the remaining items because we have selected these 0s.

        if r>0:
             # Checks whether we still need to select more items.

            neg=min(numNegOnes,r)  # Selects the required number of -1s from the available negative ones.

            r-=neg       # Each selected -1 decreases our total sum by 1.
            ans-=neg  # Reduces the remaining items after selecting negative ones.
        return ans # Returns the maximum sum after selecting exactly k items.