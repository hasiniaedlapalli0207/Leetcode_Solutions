class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
# brutal force 

        # c_0=0
        # c_1=0
        # c_2=0
        # for el in nums:
        #     if el==0:
        #         c_0+=1
        #     elif el==1:
        #         c_1+=1
        #     else:
        #         c_2+=1

        # index=0
        # for i in range(c_0):
        #     nums[index]=0
        #     index+=1
        # for i in range(c_1):
        #     nums[index]=1
        #     index+=1
        # for i in range(c_2):
        #     nums[index]=2
        #     index+=1

# optimal appraoch 
        n=len(nums)
        low=0
        mid=0
        high=n-1

        while mid <= high:

            if nums[mid]==0:
                nums[low],nums[mid]=nums[mid],nums[low]
                low+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else :
                nums[high],nums[mid]=nums[mid],nums[high]
                high-=1
        