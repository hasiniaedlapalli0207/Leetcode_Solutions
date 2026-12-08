class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:


        # optimal using functions 
        def process(string):
            st=[]
            for ch in string:
        
                if st and ch=="#" :
                    st.pop()
                elif ch!="#":
                    st.append(ch)

            return "".join(st)
        a=process(s)
        b=process(t)

        return a==b


        # brute force 
        # st1=[]
        # st2=[]
        # for ch in s:
        #     if ch=="#" and st1:
        #         st1.pop()
        #     elif ch!="#":

        #         st1.append(ch)

        # for ch in t:
        #     if ch == "#" and st2:
        #         st2.pop()
        #     elif ch!="#":
        #         st2.append(ch)

        # return st1==st2