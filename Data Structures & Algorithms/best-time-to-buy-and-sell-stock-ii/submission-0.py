class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0

        l = 0
        r = 1

        while r < len(prices):
            if prices[r] > prices[l]:
                maxProfit += prices[r] - prices[l]

            l += 1 
            r += 1

        return maxProfit