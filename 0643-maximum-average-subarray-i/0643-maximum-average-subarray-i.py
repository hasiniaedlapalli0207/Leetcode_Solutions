class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
       
        max_avg=float('-inf')
        n=len(nums)
        left=0
        sum=0

        for right in range(n):
            sum+=nums[right]

            if right-left ==k:
                sum-=nums[left]
                left+=1
            if right - left +1==k :
                max_avg=max(max_avg,sum/float(k))
        return max_avg