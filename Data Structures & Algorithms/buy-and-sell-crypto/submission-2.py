class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        r = 0
        l = 0
        currProfit = 0

        while r < len(prices):

            if prices[l] < prices[r]:
                currProfit = max(prices[r] - prices[l], currProfit)
            else:
                l = r
            r += 1
        return currProfit