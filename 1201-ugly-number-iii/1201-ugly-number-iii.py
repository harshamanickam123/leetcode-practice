class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab=math.lcm(a,b)
        ac=math.lcm(a,c)
        bc=math.lcm(b,c)
        abc=math.lcm(ab,c)
        def count(x):
            return (x//a+x//b+x//c-x//ab-x//ac-x//bc+x//abc)

        l=1
        h=2*10**9
        while l<=h:
            mid=(l+h)//2
            if count(mid)>=n:
                h=mid-1
            else:
                l=mid+1
        return l