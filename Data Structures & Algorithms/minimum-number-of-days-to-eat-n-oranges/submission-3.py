class Solution:
    def minDays(self, n: int) -> int:
        
        queue = [(0, n)]
        D = defaultdict(lambda : float("inf"))
        while queue:
            d, x = heapq.heappop(queue)
            if x == 0:
                return d
            if x % 2 == 0 and D[x // 2] > d + 1:
                heapq.heappush(queue, (d + 1, x // 2))
                D[x // 2] = d + 1
            if x % 3 == 0 and D[x // 3] > d + 1:
                heapq.heappush(queue, (d + 1, x // 3))
                D[x // 3] = d + 1
            if D[x - 1] > d + 1:
                heapq.heappush(queue, (d + 1 , x - 1))
        