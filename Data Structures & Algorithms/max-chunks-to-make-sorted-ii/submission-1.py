class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        arr = sorted(enumerate(arr), key = lambda x: (x[1], x[0]))
        arr = list(map(lambda x: x[0], arr))
        res = 0
        i = 0
        base_rank = 0
        while i < len(arr):
            j = i
            chunk = [arr[j]]
            max_chunk_rank = arr[j]
            j += 1
            while max_chunk_rank != base_rank + len(chunk) - 1 and j < len(arr):
                chunk.append(arr[j])
                max_chunk_rank = max(max_chunk_rank, arr[j])
                j += 1
            base_rank = max_chunk_rank + 1
            res += 1
            i += len(chunk)
        return res