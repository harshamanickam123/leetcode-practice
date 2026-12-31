from collections import Counter
class Solution:
    def numMatchingSubseq(self, s: str, words: list[str]) -> int:
        v=0
        c=Counter(words)
        for w,f in c.items():
            if not set(w) <= set(s):
                continue
            i=iter(s)
            if all(ch in i for ch in w):
                v+=f
        return v