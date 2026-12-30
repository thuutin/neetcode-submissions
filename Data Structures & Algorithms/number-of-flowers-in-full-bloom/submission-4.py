class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        res = [0] * len(people)
        people_to_index = defaultdict(list)
        for i, p in enumerate(people):
            people_to_index[p].append(i)
        
        people = sorted(set(people))
        starts = [f[0] for f in flowers]
        ends = [f[1] for f in flowers]
        heapq.heapify(starts)
        heapq.heapify(ends)
        curr = 0
        for p in people:
            while starts and starts[0] <= p:
                heapq.heappop(starts)
                curr += 1
            while ends and ends[0] < p:
                heapq.heappop(ends)
                curr -= 1
            for index in people_to_index[p]:
                res[index] = curr
        return res
            