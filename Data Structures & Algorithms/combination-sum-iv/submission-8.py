class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        from functools import cache
        nums.sort()
        dp = {}
        dp[0] = 1
        M = nums[-1]
        kk = [0]
        for k in range(1, target + 1):
            dp[k] = 0
            for x in nums:
                if k >= x:
                    dp[k] += dp[k - x]
            heapq.heappush(kk, k)
            while kk and kk[0] < k - M - 1:
                x = heapq.heappop(kk)
                del dp[x]
        return dp[target]
