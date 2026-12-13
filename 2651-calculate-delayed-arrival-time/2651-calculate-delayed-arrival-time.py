class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        a=arrivalTime+delayedTime
        if a==24:
            return 0
        elif a>24:
            return a-24
        else:
            return a