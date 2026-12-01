class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        current_max_profit = 0
        current_min = float('inf')
        
        # i, j = 0, 1
        # while j < len(prices):
        #     profit = max(prices[j] - prices[i], 0)
        #     j += 1


        for i in range(len(prices)):
            if prices[i] < current_min:
                current_min = prices[i]
                continue

            profit = prices[i] - current_min
            current_max_profit = max(current_max_profit, profit)
        
        return current_max_profit

