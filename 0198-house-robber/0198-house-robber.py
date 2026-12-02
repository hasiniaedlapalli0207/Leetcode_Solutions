class Solution(object):
    def rob(self, nums):
        rob1,rob2=0,0
        for i in nums:
            take=max(rob1+i,rob2)
            rob1=rob2
            rob2=take
        return rob2