class Solution:
    def reorganizeString(self, s: str) -> str:
        C = Counter(s)
        heap = []
        for k, v in C.items():
            heapq.heappush(heap, (-v, k))
        res = []
        prev = None
        while heap:
            _, c = heapq.heappop(heap)
        
            res.append(c)
            C[c] -= 1
            if C[c] == 0:
                del C[c]
            
            if len(res) > 1:
                prev_c = res[-2]
                if prev_c in C:
                    f = C[prev_c]
                    heapq.heappush(heap, (-f, prev_c))
        if len(res) < len(s):
            return ""
        return "".join(res)