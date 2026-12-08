class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        N = len(prices)
        for i in range(N):
            for j in range(i+1, N):
                if prices[j] - prices[i] > profit:
                    profit = prices[j] - prices[i]
        return profit

        