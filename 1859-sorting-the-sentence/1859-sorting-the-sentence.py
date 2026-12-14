class Solution:
    def sortSentence(self, s: str) -> str:
        ans=[0]*len(s.split(" "))
        print(ans)
        for i in s.split(" "):
            s1=int(i[-1])
            v=i[:-1]
            ans[s1-1]=v
        return " ".join(ans)