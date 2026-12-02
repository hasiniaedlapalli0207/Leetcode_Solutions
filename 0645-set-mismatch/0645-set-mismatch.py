class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        x=set()

        for i in nums:
            # for num in x: 
                if i in x:
                    duplicate = i
                else:
                    x.add(i)
        for i in range(1,len(nums)+1):
            if i not in x:
                missing = i

        return [duplicate, missing]
