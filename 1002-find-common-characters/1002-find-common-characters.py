from collections import Counter
class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        c=Counter(words[0]) 
        for w in words[1:]:
            c&=Counter(w) # we use '&' operator to find the common characters
        return list(c.elements())