class Solution:
    def capitalizeTitle(self, title: str) -> str:
        s=""
        for i in title.split():
            if len(i)==1 or len(i)==2:
                s+=i.lower()
            else:
                a=i.title()
                s+=a
            s+=" "
        return s.strip()