class Solution(object):
    def searchRange(self, nums, target):
        # target =int(input())
        result=[]
        for i in range(len(nums)):
            if nums[i]==target :
                result.append(i)
        if len(result)==0:
            return [-1,-1]

        return [result[0] , result[-1]]