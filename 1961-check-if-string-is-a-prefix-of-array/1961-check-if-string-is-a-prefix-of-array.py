class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        v=""
        for w in words:
            v+=w
            if s==v:
                return True
            elif len(v)>len(s):
                return False
        return False