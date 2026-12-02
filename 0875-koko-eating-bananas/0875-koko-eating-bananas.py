import math
class Solution(object):
    def minEatingSpeed(self, piles, h):
        left=1
        right=max(piles)
        # hours=h
        # res=right
        while left<=right:
            mid=(left+right)//2
            s=0
            for i in piles:
                s+=math.ceil(float(i)/mid)

            if s>h:
                left=mid+1
            else:
                right=mid-1
        return left