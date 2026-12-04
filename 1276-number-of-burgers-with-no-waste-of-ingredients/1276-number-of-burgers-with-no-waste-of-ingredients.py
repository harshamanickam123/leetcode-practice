class Solution:
    def numOfBurgers(self, tomato: int, cheese: int) -> list[int]:
        if tomato%2!=0:
            return []
        x=(tomato-2*cheese)//2
        y=cheese-x
        if x>=0 and y>=0:
            return [x,y]
        else:
            return []