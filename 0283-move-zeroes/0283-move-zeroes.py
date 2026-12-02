class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # brute force solution 

        
        # result=[]
        # for x in nums:
        #     if x!=0:
        #         result.append(x)

        # zeros=len(nums)-len(result)

        # for i in range(zeros):
        #     result.append(0)

        # for i in range(len(nums)) :
        #     nums[i]=result[i]



# optimal solution 
        j=0
        for i in range(len(nums)):
            if nums[i]!=0:
                nums[i],nums[j] = nums[j],nums[i]
                j+=1

       