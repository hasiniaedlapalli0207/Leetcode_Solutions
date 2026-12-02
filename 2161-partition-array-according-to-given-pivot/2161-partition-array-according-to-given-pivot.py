class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        less_pivot=[]
        more_pivot=[]
        eq_pivot=[]
        # total=less_pivot + more_pivot + eq_pivot
        for i in nums:
            if i<pivot:
                
                less_pivot.append(i)
            elif i>pivot:
                more_pivot.append(i)
                
            else :
                eq_pivot.append(i)
                
                
        return less_pivot +  eq_pivot+ more_pivot 