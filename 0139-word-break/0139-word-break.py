class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        memo={}
        def back(ind):
            if ind==len(s):
                return True
            if ind in memo:
                return memo[ind]
            for w in wordDict:
                if s.startswith(w,ind):
                    if back(ind+len(w)):
                        memo[ind]=True
                        return True
            memo[ind]=False
            return False
        return back(0)

