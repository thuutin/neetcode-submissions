class Solution:
    def minDays(self, n: int) -> int:
        
        queue = [(0, n)]
        D = defaultdict(lambda : float("inf"))
        while queue:
            d, x = heapq.heappop(queue)
            if x == 0:
                return d
            d += 1
            if x % 2 == 0 and D[x // 2] > d:
                heapq.heappush(queue, (d, x // 2))
                D[x // 2] = d
            if x % 3 == 0 and D[x // 3] > d:
                heapq.heappush(queue, (d, x // 3))
                D[x // 3] = d
            if D[x - 1] > d:
                heapq.heappush(queue, (d, x - 1))
                D[x - 1] = d
            
        