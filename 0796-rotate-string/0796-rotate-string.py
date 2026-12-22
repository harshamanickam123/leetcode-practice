class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s)!=len(goal):
            return False
        return goal in (s+s)
        #when we add that string two time which is concatenate , and we check that target string exsist or not