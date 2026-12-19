'''
class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
'''
class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        i = 0
        result = [0] * len(prices)
        while i<len(prices):
            j = i+1
            while j < len(prices):
                if prices [j] <= prices [i]:
                    discount = prices[i] - prices[j]
                    result[i] = discount
                    if discount == 0: result[i] = discount = -1
                    break
                j += 1
            i += 1
        final = [val_prices if val_result == 0 else val_result for val_prices, val_result in zip(prices, result)]
        final = [0 if val_prices == -1 else val_prices for val_prices in final]
        print(result)
        return final

a = Solution()
print(a.finalPrices([10,1,1,6]))