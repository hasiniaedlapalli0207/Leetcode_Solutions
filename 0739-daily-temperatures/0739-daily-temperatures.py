class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        nums=temperatures

        n=len(nums) 
        res=[0]*(n)
        st=[]
        for i in range(n-1,-1,-1):
            cur_ele=nums[i]
            while len(st)!=0 and cur_ele >= nums[st[-1]]:
                st.pop()
            if len(st)!=0:
                res[i]=st[-1]-i 
            
            st.append(i)
        return res



        # t=temperatures
        # n=len(t)
        # res=[0] * n
        
        # for i in range(n):
        #     for j in range(i+1,n):
        #         if t[j]>t[i]:
        #             res[1]=j-i
        #             break
        # return res

       