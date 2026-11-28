# class Solution:
#     def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        


from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        
        # Count frequency of each factor (1 <= factor_i <= n)
        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1
            
        # multiples[f] = total number of items whose factor is divisible by f
        multiples = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] > 0:
                for m in range(f, n + 1, f):
                    multiples[f] += freq[m]
                    
        # Sort items by price ascending
        items.sort(key=lambda x: x[1])
        min_price = items[0][1]
        
        total_items = 0
        for factor, price in items:
            # A 2-for-1 bundle at `price` is only worthwhile if price < 2 * min_price
            if price >= 2 * min_price:
                break
                
            max_free = multiples[factor] - 1
            if max_free <= 0:
                continue
                
            can_buy = min(max_free, budget // price)
            if can_buy == 0:
                break
                
            total_items += can_buy * 2
            budget -= can_buy * price
            
        # Spend all remaining budget on the single cheapest item
        total_items += budget // min_price
        
        return total_items