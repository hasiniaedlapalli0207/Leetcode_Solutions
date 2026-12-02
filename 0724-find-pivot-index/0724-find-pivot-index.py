class Solution:
    def pivotIndex(self, nums: list[int]) -> int:

        # optimal approch

        t_s=sum(nums)
        l_s=0
        n=len(nums)

        for i in range(n):
            r_s = t_s - l_s - nums[i]
            
            if r_s==l_s:
                return i
            l_s+=nums[i]
        return -1
        

        # brute force 

        # for i in range(n):
        #     ls=0
        #     rs=0
        #     for j in range(i):
        #         ls+=nums[j]
        #     for j in range(i+1,n):
        #         rs+=nums[j]
        #     if ls==rs:
        #         return i
        # return -1
