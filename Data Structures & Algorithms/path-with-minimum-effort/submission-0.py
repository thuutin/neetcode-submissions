class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        min_effort = defaultdict(lambda : float("inf"))
        pq = [(0, 0, 0)]
        while pq:
            e, i, j = heapq.heappop(pq)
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
                if min_effort[(ni, nj)] <= ne:
                    continue
                min_effort[(ni, nj)] = ne
                heapq.heappush(pq, (ne, ni, nj))
        return None