class Solution:
    def restoreString(self, s: str, ind: list[int]) -> str:
        v=['']*len(s)
        for i in range(len(s)):
            v[ind[i]]=s[i]
        return "".join(v)
