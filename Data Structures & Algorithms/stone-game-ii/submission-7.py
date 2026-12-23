class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        from functools import cache
        suff = [0] * len(piles)
        suff[-1] = piles[-1]
        for i in range(len(piles) - 2, -1, -1):
            suff[i] = suff[i + 1] + piles[i]
        C = {}
        def dp(i, M):
            if i >= len(piles):
                return 0
            if (i, M) in C:
                return C[(i, M)]
            diff = 0
            for x in range(1, M+1):
                if i + x > len(piles):
                    break
                score = suff[i] - dp(i + x, max(2 * x, M))
                diff = max(diff, score)
            C[(i, M)] = diff
            return diff

        return dp(0, 2)
