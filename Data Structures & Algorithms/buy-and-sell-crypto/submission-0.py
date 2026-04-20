class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # When I iterate over the arr keep track of the min element seen till that point and compare it to current
        # If curr < then update min element, else compare price diff to max seen till now
        minVal, maxProfit = prices[0], 0
        for i in prices:
            minVal = min(minVal, i)
            maxProfit = max(maxProfit, i - minVal)
        return maxProfit
