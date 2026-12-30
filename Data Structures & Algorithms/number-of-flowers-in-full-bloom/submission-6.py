class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        res = [0] * len(people)
        people = sorted(enumerate(people), key = lambda x: (x[1], x[0]))
        starts = [f[0] for f in flowers]
        ends = [f[1] for f in flowers]
        heapq.heapify(starts)
        heapq.heapify(ends)
        curr = 0
        for i, p in people:
            while starts and starts[0] <= p:
                heapq.heappop(starts)
                curr += 1
            while ends and ends[0] < p:
                heapq.heappop(ends)
                curr -= 1
            res[i] = curr
        return res