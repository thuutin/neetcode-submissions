class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        st = deque()
        12
        11
        import bisect
        res = [0] * len(heights)
        for i in range(len(heights) - 1, -1, -1):
            h = heights[i]
            index = bisect.bisect_left(st, h)
            res[i] = index
            if index < len(st):
                res[i] += 1
            if i < len(heights) - 1:
                res[i] = max(res[i], 1)
            
            #print(h, st)
            # count # people higher than me in the stack. binary search
            # remove left most people whose height is shorter than heights[i]
            while st and st[0] < h:
                st.popleft()
            st.appendleft(h)
        return res