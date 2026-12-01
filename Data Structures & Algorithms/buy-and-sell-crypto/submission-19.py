class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        current_max_profit = 0
        current_min = float('inf')
        
        for price in prices:
            if price < current_min:
                current_min = price
                continue

            profit = price - current_min
            current_max_profit = max(current_max_profit, profit)
        
        return current_max_profit

