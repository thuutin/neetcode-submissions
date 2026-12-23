class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        from functools import cache
        nums.sort()
        dp = [0] * (target + 1)
        dp[0] = 1
        for k in range(1, target + 1):
            for x in nums:
                if k >= x:
                    dp[k] += dp[k - x]
        return dp[target]
