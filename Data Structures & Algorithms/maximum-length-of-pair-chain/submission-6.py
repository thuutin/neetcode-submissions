class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        import sys
        sys.setrecursionlimit(10**6)

        pairs.sort()
        from functools import cache
        @cache
        def dp(i):
            if i >= len(pairs):
                return 0
            skip = dp(i + 1)
            start = i + 1
            end = len(pairs)
            while start < end:
                mid = (start + end) // 2
                if mid >= len(pairs) or pairs[mid][0] > pairs[i][1]:
                    end = mid
                else:
                    start = mid + 1
            take = 1 + dp(start)
            return max(take, skip)
            
        return dp(0)