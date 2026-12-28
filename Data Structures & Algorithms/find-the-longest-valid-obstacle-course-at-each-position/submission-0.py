class Solution:
    def longestObstacleCourseAtEachPosition(self, obstacles: List[int]) -> List[int]:
        import bisect
        res = [1]
        dp = [obstacles[0]]
        for i in range(1, len(obstacles)):
            #print(i, dp)
            if obstacles[i] >= dp[-1]:
                dp.append(obstacles[i])
                res.append(len(dp))
            else:
                index = bisect.bisect_right(dp, obstacles[i])
                dp[index] = obstacles[i]
                res.append(index + 1)
        return res
