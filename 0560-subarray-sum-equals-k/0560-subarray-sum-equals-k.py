class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # n=len(nums)
        # count=0
        # for i in range(n):
        #     total=0
        #     for j in range(i,n):
        #         total+=nums[j]
        #         if total==k:
        #             count+=1
        # return count


        cs=0
        prefix_map={0:1}
        n=len(nums)
        count=0
        for i in range(n):
            cs+=nums[i]
            req=cs-k
            if req in prefix_map:
                count+=prefix_map[req]
            prefix_map[cs]=prefix_map.get(cs,0)+1
        return count