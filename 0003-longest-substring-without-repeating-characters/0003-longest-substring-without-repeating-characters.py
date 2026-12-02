class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # ans=0
        # n=len(s)
        # for i in range(n):
        #     seen=set()
        #     for j in range(i,n):
        #         if s[j] in seen :
        #             break
        #         seen.add(s[j])
        #         length=j-i+1
        #         ans=max(ans,length)
        # return ans

        ans=0
        n=len(s)
        left=0

        seen=set()
        for right in range(n):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            seen.add(s[right])
            ans=max(ans,right-left+1)
        return ans
