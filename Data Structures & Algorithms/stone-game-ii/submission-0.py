class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        from functools import cache
        @cache
        def dp(i, alice, M):
            if i >= len(piles):
                return 0
            diff = []
            s = 0
            for x in range(1, 2 * M + 1):
                if i + x - 1 >= len(piles):
                    break
                score = dp(i + x, not alice, max(x, M))
                if alice:
                    s += piles[i + x - 1]
                else:
                    s -= piles[i + x - 1]
                diff.append(score + s)
            if alice:
                return max(diff)
            else:
                return min(diff)

        good_diff = dp(0, True, 1)
        return (sum(piles) + good_diff) // 2
        # a + b = sum
        # a - b = good_diff
        # a 
