class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)
        variables = set()
        for i in range(len(equations)):
            a, b = equations[i]
            w = values[i]
            adj[b].append((a, 1/ w))
            adj[a].append((b, w))
            variables.update([a, b])
        
        def compute(c, d):
            queue = deque([(c, 1)])
            visit = set()
            while queue:
                x, w = queue.popleft()
                if x == d:
                    return w
                if x in visit:
                    continue
                visit.add(x)
                for y, ww in adj[x]:
                    queue.append((y, ww * w))
            return -1

        res = []
        for c, d in queries:
            if c not in variables or d not in variables:
                res.append(-1)
                continue
            div = compute(c, d)
            if div != -1:
                res.append(div)
            else:
                res.append(1 / compute(d, c))
        return res