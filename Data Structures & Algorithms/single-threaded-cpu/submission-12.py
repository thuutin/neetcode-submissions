class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        h = []
        for i, (e, p) in enumerate(tasks):
            h.append((e, i, p))
        h.sort(reverse = True)
        T = 0
        res = []
        queue = []
        while h or queue:
            while h and h[-1][0] <= T:
                e, i, p = h.pop()
                heapq.heappush(queue, (p, i, e))
            if not queue:
                T = h[-1][0]
                continue
            p, i, e = heapq.heappop(queue)
            T = max(T, e)
            T += p
            res.append(i)
        return res

