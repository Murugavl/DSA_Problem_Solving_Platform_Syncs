class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minimum = min(prices)

        for i in range(0, len(prices)):
            if prices[i] == minimum:
                min_index = i
        
        maximum = max(prices[min_index:])
        return maximum - minimum
