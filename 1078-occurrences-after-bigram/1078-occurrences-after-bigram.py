class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> list[str]:
        l=[]
        text=text.split(" ")
        for i in range(len(text)-2):
            if text[i]==first and text[i+1]==second:
                l.append(text[i+2])
        return l