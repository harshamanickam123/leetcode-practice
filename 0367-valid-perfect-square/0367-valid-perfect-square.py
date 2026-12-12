class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        l=1
        h=n
        while l<=h:
            m=(l+h)//2
            if m*m==n:
                return True
            elif m*m<n:
                l=m+1
            else:
                h=m-1
        return False
