class Solution:
    def simplifyPath(self, path: str) -> str:
        path=path.split("/")
        st=[]
        for ch in path :
            if ch =="" or ch==".":
                continue
            elif ch=="..":
                if len(st)!=0:
                    st.pop()
            else:
                st.append(ch)
        return ("/"+"/".join(st))
        