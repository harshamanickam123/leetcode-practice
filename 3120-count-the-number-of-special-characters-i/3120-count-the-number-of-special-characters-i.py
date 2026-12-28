class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        a=set(word)
        print(a)
        v=0
        for i in a:
            if i.islower() and i.upper() in a:
                v+=1
        return v