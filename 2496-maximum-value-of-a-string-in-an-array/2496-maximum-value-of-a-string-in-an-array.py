class Solution:
    def maximumValue(self, strs: list[str]) -> int:
        mx=0
        for i in strs:
            if i.isalnum() and not i.isdigit():
                mx=max(mx,len(i))
            elif i.isalpha():
                mx=max(mx,len(i))
            elif i.isdigit():
                a=int(i)
                mx=max(mx,a)
        return mx
