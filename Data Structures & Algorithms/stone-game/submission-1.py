class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        from functools import cache
        pref = [0] * len(piles)
        pref[0] = piles[0]
        for i in range(1, len(piles)):
            pref[i] = pref[i - 1] + piles[i]
        @cache
        def dp(i, j):
            if i > j:
                return 0
            s = pref[j] 
            if i >= 1:
                s -= pref[i - 1]
            first = s - dp(i + 1, j)
            last = s - dp(i, j - 1)
            return max(first, last)

        return dp(0, len(piles) - 1) > 0