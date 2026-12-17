class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        start = 0
        end = heights[0][0]
        for row in heights:
            end = max(end, max(row))
        def check(k):
            q = deque([(0, 0)])
            visit = set([(0, 0)])
            while q:
                i, j = q.popleft()
                if i == len(heights) - 1 and j == len(heights[0]) - 1:
                    return True
                for di, dj in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                    ni = di + i
                    nj = dj + j
                    if ni < 0 or ni >= len(heights) or nj < 0 or nj >= len(heights[0]):
                        continue
                    if (ni, nj) in visit:
                        continue
                    ne = abs(heights[ni][nj] - heights[i][j])
                    if ne > k:
                        continue
                    q.append( (ni, nj))
                    visit.add((ni, nj))
            return False
                
        while start < end:
            mid = (start + end) // 2
            if check(mid):
                end = mid
            else:
                start = mid + 1
        return start
