class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        st=[]
        s2=[]
        for i in range(len(s)):
            if s[i]=='#' :
                if st:
                    st.pop()
            else:
                st.append(s[i])
        for j in range(len(t)):
            if t[j]=='#':
                if s2:
                    s2.pop()
            else:
                s2.append(t[j])
        return st==s2