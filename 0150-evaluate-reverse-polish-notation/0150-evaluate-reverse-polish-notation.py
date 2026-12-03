class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st=[]
        for ch in tokens:
            if ch in "*+/-":
                b=int(st.pop())
                a=int(st.pop())

                if ch=="*":
                    st.append(a*b)
                elif ch=="+":
                    st.append(a+b)
                elif ch=="/":
                    st.append(a/b)
                else:
                    st.append(a-b)
            else:
                st.append(ch)
        return int( st[-1])
            
