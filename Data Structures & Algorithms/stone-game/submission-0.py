class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        from functools import cache
        @cache
        def dp(i, j, alice):
            if i > j:
                return 0
            
            first = piles[i] + dp(i + 1, j, not alice)
            last = piles[j] + dp(i, j - 1, not alice)
            if alice:
                return max(first, last)
            else:
                return min(first, last)

        return dp(0, len(piles) - 1, True) > 0