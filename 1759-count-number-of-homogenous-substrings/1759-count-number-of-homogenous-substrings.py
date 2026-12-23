class Solution:
    def countHomogenous(self, s: str) -> int:
        c=1  # Tracks the length of consecutive same characters( we set c=1 because it includes 1st value also)
        ans=1  # Counts valid substrings, including the first character ( we add the consecutive element to this value )
        n=len(s)
        for i in range(1,n): # Traverses the string from the second character.
            if s[i]==s[i-1]:  # Checks whether the current and previous characters match
                c+=1 # Extends the current consecutive character sequence (if previous elements are equal means we add that to count)
            else:
                c=1 # Starts a new sequence from the current character (else start count again from 1 to start new group of same value)
            ans+=c  # Adds all new homogenous substrings ending here.
        return ans %(10**9+7)
            