class Solution:
    def resultingString(self, s: str) -> str:
        x=[]
        for i in s:
            if x and (abs(ord(x[-1])-ord(i))==1 or abs(ord(x[-1])-ord(i))==25):
                x.pop()
                continue
            x.append(i)
        return "".join(x)