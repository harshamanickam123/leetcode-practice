class Solution:
    def calPoints(self, operations: list[str]) -> int:
        s=[]
        for i in range(len(operations)):
            if operations[i]=='C':
                s.pop()
            elif operations[i]=='D':
                a=s[-1]*2
                s.append(a)
            elif operations[i]=="+":
                b=s[-1]+s[-2]
                s.append(b)
            else:
                s.append(int(operations[i]))
        return sum(s)