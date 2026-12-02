class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        
        alt=0
        ans=0
       
        for i in gain:
            alt+=i
            # ans.append(alt)
            ans=max(ans,alt)

        return ans




