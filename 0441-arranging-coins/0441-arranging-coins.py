class Solution:
    def arrangeCoins(self, n: int) -> int:
        left=1
        right=n
        while left<=right:
            mid=(left+right)//2
            coins_needed=(mid*(mid+1))//2
            if coins_needed > n:
                right =mid- 1
            else :
                left = mid+1
        return right