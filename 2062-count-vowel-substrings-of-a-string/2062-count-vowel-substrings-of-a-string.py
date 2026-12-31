class Solution:
    def countVowelSubstrings(self, w: str) -> int:
        v=['a','e','i','o','u']
        c=0
        for i in range(len(w)):
            for j in range(i,len(w)):
                a=w[i:j+1]
                if all(ch in v for ch in a) and all(ch in a for ch in v):
                    c+=1
        return c