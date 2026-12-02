class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:


# brute force 
        # result=[]
        # n=len(nums)
        # for i in range(n):
        #     for j in range(i+1,n):
        #         for k in range(j+1,n):
        #             total=nums[i]+nums[j]+nums[k]
        #             if total==0:
        #                 triplet=sorted([nums[i],nums[j],nums[k]])
        #                 if triplet not in result:
        #                     result.append(triplet)
        # return result 


        nums.sort()
        n = len(nums)
        res = []

        for i in range(n - 2):

            if i > 0 and nums[i] == nums[i-1]:
                continue

            l = i + 1
            r = n - 1

            while l < r:

                total = nums[i] + nums[l] + nums[r]

                if total == 0:
                    res.append([nums[i], nums[l], nums[r]])

                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l-1]:
                        l += 1

                    while l < r and nums[r] == nums[r+1]:
                        r -= 1

                elif total < 0:
                    l += 1

                else:
                    r -= 1

        return res
            