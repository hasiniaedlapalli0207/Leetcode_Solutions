class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        left=0
        n=len(nums)
        total=0
        min_length = float('inf')
        for right in range(n):
            total+=nums[right]

            while total>=target:
                length = right - left+1
                min_length=min(min_length,length)
                total-=nums[left]
                left+=1
        if min_length == float('inf'):
            return 0
        else:
            return min_length

