class Solution:
    def secondHighest(self, s: str) -> int:
        f=sc=-1 #first and second we set as -1
        d={}
        for i in s:
            if i.isdigit():
                n=int(i) # converyting it into integer
                if n>f:# if that value greater than first means that first value become second and that value become first
                    sc=f
                    f=n
                elif n<f and n>sc: # if that value < first means and also that value greater than second means we set second to that value and we return the second
                    sc=n 
        return sc