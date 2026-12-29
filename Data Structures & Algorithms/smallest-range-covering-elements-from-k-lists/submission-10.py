class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        # start < min(max elements of lists)

        heap = [(l[0], i, 0) for i, l in enumerate(nums)]

        heapq.heapify(heap)
        res = heap[0][0], max(heap)[0]
        cur = heap[0][0], max(heap)[0]
        while True:
            x, li, i = heapq.heappop(heap)
            if i + 1 >= len(nums[li]):
                break
            heapq.heappush(heap, (nums[li][i + 1], li, i + 1))
            cur = heap[0][0], max(cur[1], nums[li][i + 1])
            if res[1] - res[0] > cur[1] - cur[0]:
                res = cur

        return list(res)

