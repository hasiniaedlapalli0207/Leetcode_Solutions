class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        # n=len(nums)
        # sum=0
        # max_length=0
        # for i in range(n):
        #     zc=0
        #     oc=0
        #     for j in range(i,n):
        #         if nums[j]==0:
        #             zc+=1
        #         else:
        #             oc+=1
        #         if zc==oc:
        #             max_length=max(max_length,j-i+1)
        # return max_length

        cs=0
        max_length=0
        prefix_map={0:-1}
        n=len(nums)
        for i in range(n):
            if nums[i]==0:
                cs-=1
            else:
                cs+=1
            
            if cs in prefix_map:
                length=i-prefix_map[cs]
                max_length=max(max_length,length)
            else:
                prefix_map[cs]=i
        return max_length