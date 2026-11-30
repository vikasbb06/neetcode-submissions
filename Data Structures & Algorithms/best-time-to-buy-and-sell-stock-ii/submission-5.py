class Solution(object):
    def maxProfit(self, prices):
        max = 0
        start = prices[0]

        for i in range(0 , len(prices)):
            if start < prices[i]: 
                max += prices[i] - start
            start = prices[i]

            
        return max










        