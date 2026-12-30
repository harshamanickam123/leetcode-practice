class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        l=[]
        mx=""
        for i in range(len(number)):
            if number[i]==digit:
                a=number[0:i]+number[i+1:]
                l.append(a)
        for i in l:
            mx=max(mx,i)
        return mx