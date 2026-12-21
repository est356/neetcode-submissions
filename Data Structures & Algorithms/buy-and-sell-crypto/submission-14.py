class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 0:
            return 0
        l = 0
        r = 1
        maxProfit = 0
        while r < len(prices):
            if prices[r] > prices[l]:
                maxProfit = max(prices[r] - prices[l], maxProfit)
                r += 1
            else:
                l = r
                r = l + 1
        return maxProfit        