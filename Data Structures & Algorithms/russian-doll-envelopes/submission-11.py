class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        #[[2,3], [5,4], [6,4], [6,7], [7, 8], [7, 6]]
        #[4, 7, 4, 3]
        # 1, 2, 2
        # 3 -> 1, 4 -> 2, 6 -> 3, 7 -> 3, 8 -> 4,
        # 
        import bisect
        envelopes.sort(key = lambda x: (x[0], -x[1]))
        envelopes = [x[1] for x in envelopes]
        
        dp = [envelopes[0]]

        for i in range(1, len(envelopes)):
            x = envelopes[i]
            index = bisect.bisect_left(dp, x)
            if index >= len(dp):
                dp.append(x)
            else:
                dp[index] = x
        return len(dp)
        