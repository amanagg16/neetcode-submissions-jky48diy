class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        n = len(capital)
        visited = set()
        while k:
            max_profit = -1
            max_profit_index = -1
            for i in range(n):
                if i not in visited and w >= capital[i]:
                    if profits[i] > max_profit:
                        max_profit = profits[i]
                        max_profit_index = i
                    
            w += max_profit if max_profit > 0 else 0
            visited.add(max_profit_index)
            k-=1
        
        return w