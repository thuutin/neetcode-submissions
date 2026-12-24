class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = [0] * (len(nums) - k + 1)
        q = deque()
        for i in range(len(nums)):
            x = nums[i]
            while q and x >= q[-1][0]:
                q.pop()
            q.append((x, i))
            if i >= k - 1:
                while q and q[0][1] <= i - k:
                    q.popleft()
                res[i - k + 1] = q[0][0]

        return res