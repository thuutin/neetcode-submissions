class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        from functools import cache
        suff = [0] * len(piles)
        suff[-1] = piles[-1]
        for i in range(len(piles) - 2, -1, -1):
            suff[i] = suff[i + 1] + piles[i]
        @cache
        def dp(i, M):
            if i >= len(piles):
                return 0
            diff = 0
            for x in range(1, 2 * M + 1):
                if i + x > len(piles):
                    break
                score = suff[i] - dp(i + x, max(x, M))
                diff = max(diff, score)

            return diff

        return dp(0, 1)
