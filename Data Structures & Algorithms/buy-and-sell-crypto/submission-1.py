class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #either move the buy day (drop the init) or move the sell day
        #(raise the end)
        prof = 0
        l,r = 0,1
        while r < len(prices):
            if prices[l]<prices[r]:
                prof = max(prof, prices[r]-prices[l])
            else:
                l=r
            r+=1
        return prof