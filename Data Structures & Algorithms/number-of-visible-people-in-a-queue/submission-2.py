class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        st = deque()
        12
        11
        import bisect
        res = [1] * len(heights)
        res[-1] = 0
        for i in range(len(heights) - 1, -1, -1):
            h = heights[i]
            index = bisect.bisect_left(st, h)
            res[i] = index
            if index < len(st):
                res[i] += 1

            while st and st[0] < h:
                st.popleft()
            st.appendleft(h)
        return res