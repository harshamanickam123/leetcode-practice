class Solution:
    def capitalizeTitle(self, title: str) -> str:
        s=""
        for i in title.split():
            if len(i)==1 or len(i)==2:
                s+=i.lower()
            else:
                a=i[0].capitalize()
                b=i[1:].lower()
                c=a+b
                s+=c
            s+=" "
        return s.strip()