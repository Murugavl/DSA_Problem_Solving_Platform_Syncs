class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minimum = float('inf')
        profit = 0
        max_profit = 0
        for i in range(0, len(prices)):
            if prices[i] < minimum:
                minimum = prices[i]
            profit = prices[i] - minimum
            if max_profit < profit:
                max_profit = profit
        return max_profit
