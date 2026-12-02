class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count=0
        x=len(nums)
        y=x/2
        d={}
        
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d:
            
            if d[i]>y:
                return i