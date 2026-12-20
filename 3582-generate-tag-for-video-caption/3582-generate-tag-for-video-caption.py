class Solution:
    def generateTag(self, caption: str) -> str:
        s="#"
        a=caption.split()
        if not a:
            return s
        x=a[0].lower()
        s+=x
        for i in a[1:]:
            v=i[0].upper()+i[1:].lower()
            s+=v
        return s[:100]
