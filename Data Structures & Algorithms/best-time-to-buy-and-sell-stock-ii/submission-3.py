class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        i=0
        if not prices:
            return

        for i in range(len(prices)-1):
            j=i
            temp=0

            for j in range(i+1,len(prices)):
                if prices[i]<prices[i+1]:
                    diff=prices[i+1]-prices[i]
                    temp=max(temp,diff)
            profit+=temp
        
        return profit





        