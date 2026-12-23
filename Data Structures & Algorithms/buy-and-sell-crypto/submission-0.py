class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximums = []
        length = len(prices)
        if length <= 1:
            return 0

        for i in range(length-1):
            current = prices[i]
            max_right = max(prices[i:])
            profit = max_right -current
            if profit > 0:
                maximums.append(profit)
            else:
                maximums.append(0)
        return max(maximums)

