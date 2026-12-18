class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        k=k%len(s)
        v=""
        v+=s[k:]
        x=s[:k]
        return v+x
