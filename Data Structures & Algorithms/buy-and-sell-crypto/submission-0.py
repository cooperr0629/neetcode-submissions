class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        max_prices=0
        for i in range(n):
            for j in range(i+1,n,1):
                if prices[j]>prices[i]:
                    diff=prices[j]-prices[i]
                    max_prices=max(max_prices,diff)
        return max_prices