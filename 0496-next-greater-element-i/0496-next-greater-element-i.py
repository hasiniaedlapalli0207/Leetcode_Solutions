class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        d={}
        st=[]
        for i in range(len(nums2)-1,-1,-1):
            ele = nums2[i]
            while len(st)!=0 and ele> st[-1]:
                st.pop()
            if len(st)==0:
                d[ele]=-1
            else:
                d[ele] = st[-1]
            st.append(ele)
        print(d)
        res=[]
        for i in range(len(nums1)):
            res.append(d[nums1[i]])
        return res