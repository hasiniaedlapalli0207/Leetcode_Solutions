class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # result = []
        count=0
        maxi=0
        for i in nums:
            if i==1:
                count+=1
                maxi=max(maxi,count)
                # result.append(count)
            else:
                count=0
        return maxi