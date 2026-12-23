class Solution:
    def maxPower(self, s: str) -> int:
        mx=1 # Stores the maximum consecutive character count(start with 1 , because we are checking from (1,n) right ,if there is a word='j'  means the loop doesnot even start right, so we wanted to initially set mx=1 just because the loop starting from 2nd value )
        c=1 # Tracks the current consecutive character count(the same way , the loop starts from 1 , so we want to include first character also)
        for i in range(1,len(s)):
            if s[i]==s[i-1]: #Checks whether the current and previous characters are equal(if checks whether the previous elements are equal  )
                c+=1 # Increases the count if characters are equal
            else:
                c=1 # Resets count when a different character appears.
            mx=max(mx,c)      # Updates the maximum consecutive count
        return mx