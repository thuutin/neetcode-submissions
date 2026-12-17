class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        pq = [(0, 0, 0)]
        visit = set()
        while pq:
            e, i, j = heapq.heappop(pq)
            if (i, j) in visit:
                continue
            visit.add((i, j))
            if i == len(heights) - 1 and j == len(heights[0]) - 1:
                return e
            for di, dj in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                ni = i + di
                nj = j + dj
                if ni < 0 or ni >= len(heights):
                    continue
                if nj < 0 or nj >= len(heights[0]):
                    continue
                d = abs(heights[ni][nj] - heights[i][j])
                ne = max(d, e)
                heapq.heappush(pq, (ne, ni, nj))
        return None