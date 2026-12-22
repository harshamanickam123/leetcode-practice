class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        l=0
        r=0
        f=False
        for i in range(len(word)):
            if ch==word[i]:
                r=i
                f=True
                break
        a=word[l:r+1]
        s=a[::-1]
        word=s+word[r+1:]
        if not f:
            return word
        else:
            return word
        