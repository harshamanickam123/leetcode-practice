class Solution:
    def threeSumMulti(self, arr: list[int], target: int) -> int:
        arr.sort()
        n=len(arr)
        c=0
        mod=10**9+7
        for i in range(n):
            l=i+1
            r=n-1
            while l<r:
                s=arr[i]+arr[l]+arr[r]
                if  s== target:
                    if arr[l]==arr[r]:
                        cu=r-l+1
                        c+=cu*(cu-1)//2
                        break
                    else:
                        a=1
                        b=1
                        while l+1<r and arr[l]==arr[l+1]:
                            a+=1
                            l+=1
                            
                        while r-1>l and arr[r]==arr[r-1]:
                            b+=1
                            r-=1
                        c+=a*b
                    l+=1
                    r-=1

                elif s<target:
                    l+=1
                else:
                    r-=1
        return c%mod