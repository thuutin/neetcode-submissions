class Solution:
    def numSquares(self, n: int) -> int:
        from functools import cache
        @cache
        def dp(k):
            if k == 0:
                return 0
            min_count = float("inf")
            x = 1
            while x * x <= k:
                count = 1 + dp(k - x * x)
                min_count = min(min_count, count)
                x += 1
            return min_count
        return dp(n)
