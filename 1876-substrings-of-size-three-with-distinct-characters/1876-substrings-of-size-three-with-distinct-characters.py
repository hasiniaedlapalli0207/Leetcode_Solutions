class Solution:
    def countGoodSubstrings(self, s: str) -> int:
# brute force 

        # n=len(s)
        # substring=""
        # c=0
        # for i in range(n):
        #     for j in range(n):
        #         temp =""
        #         for k in range(i,j+1):
        #             temp+=s[k]
        #         if len(temp) == 3 and len(set(temp))==3:
        #             c+=1
        # return c



# sliding window
        new=""
        n=len(s)
        left=0
        c=0

        for right in range(n):
            new+=s[right]
            if right -left==3:
                new=new[1:]
                left+=1
            if right - left +1==3:
                if len(new)==len(set(new)):
                    c+=1
        return c 


