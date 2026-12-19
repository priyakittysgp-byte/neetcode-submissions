class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        for buy in range(len(prices)-1):
            sell=buy+1
            while sell<len(prices):
                if prices[buy] < prices[sell]:
                    profit = max(profit, prices[sell]-prices[buy])
                sell+=1
        return profit if profit else 0