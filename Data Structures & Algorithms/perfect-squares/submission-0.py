class Solution:
    def numSquares(self, n: int) -> int:
        from functools import cache
        @cache
        def dp(k):
            if k == 0:
                return 0
            min_count = float("inf")
            for x in range(1, 101):
                if x * x > k:
                    break
                
                count = 1 + dp(k - x * x)
                min_count = min(min_count, count)
            return min_count
        return dp(n)
