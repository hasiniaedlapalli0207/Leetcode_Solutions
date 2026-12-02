class Solution(object):
    def maxProfit(self, prices):
        mini=float("inf")
        profit=0
        for i in prices:
            mini =min(i,mini)
            profit=max(profit,i-mini)
        return profit