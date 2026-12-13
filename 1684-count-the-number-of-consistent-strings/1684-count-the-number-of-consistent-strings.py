class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:

        v=0
        for i in words:
            c=0
            for j in i:
                if j in allowed:
                    c+=1

            if c==len(i):
                v+=1
        return v