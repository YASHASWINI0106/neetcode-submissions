class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price=float('inf')
        maxProfit=0

        for price in prices:
            if price<min_price:
                min_price=price
            elif price-min_price>maxProfit:
                maxProfit=price-min_price
        return maxProfit 

        