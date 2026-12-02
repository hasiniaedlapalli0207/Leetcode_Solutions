class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        result=[]
       
        x=nums[:n]
        y=nums[n:]
            
        for i in range(n):
            result.append(x[i])
            result.append(y[i])
        return result