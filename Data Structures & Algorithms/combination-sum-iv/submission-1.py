class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        from functools import cache
        @cache
        def dp(k):
            if k == 0:
                return 1
            ways = 0
            for x in nums:
                if x <= k:
                    ways += dp(k - x)
            return ways
        return dp(target)