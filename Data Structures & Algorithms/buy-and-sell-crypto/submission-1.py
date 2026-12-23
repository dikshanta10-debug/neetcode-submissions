class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = float('inf')
        best = 0
        for i in range(len(prices)):
            if prices[i] < lowest:
                lowest = prices[i]
            best = max(best, prices[i] - lowest)
        return best