class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        pairs.sort()
        from functools import cache
        dp = [0] * len(pairs)
        dp[-1] = 1
        for i in range(len(dp) - 2, -1, -1):
            skip = dp[i + 1]
            start = i + 1
            end = len(pairs)
            while start < end:
                mid = (start + end) // 2
                if mid >= len(pairs) or pairs[mid][0] > pairs[i][1]:
                    end = mid
                else:
                    start = mid + 1
            if start >= len(pairs):
                take = 1
            else:
                take = 1 + dp[start]
            dp[i] = max(take, skip)
  
        return dp[0]