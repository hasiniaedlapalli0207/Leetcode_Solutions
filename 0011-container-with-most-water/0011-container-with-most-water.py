class Solution:
    def maxArea(self, height: list[int]) -> int:
        # n=len(height)
        max_area=0

        # for i in range(n):
        #     for j in range(i+1,n):
        #         width = j-i
        #         h=min(height[i],height[j])
        #         a=width *h
        #         max_area=max(max_area,a)
        # return max_area



        # two pointers 
        n=len(height)
        l=0
        r=n-1

        while l<r:
            width =r-l
            h=min(height[l],height[r])
            a=width * h

            max_area=max(max_area,a)

            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return max_area
