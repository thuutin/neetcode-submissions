class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        window = []
        res = []
        for i, x in enumerate(nums):
            heapq.heappush(window, (-x, i))
            if i >= k - 1:
                while window and window[0][1] <= i - k:
                    heapq.heappop(window)
                res.append(-window[0][0])
        return res