class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        n = len(heights)
        m = len(heights[0])
        components = [x for x in range(n * m)]
        def component_index(i, j):
            return i * m + j
        def union(u, v):
            cu = find(u)
            cv = find(v)
            if cu == cv:
                return 
            components[cu] = cv

        def find(u):
            if u == components[u]:
                return u
            components[u] = find(components[u])
            return components[u]
            
        edges = defaultdict(list)
        for i in range(n):
            for j in range(m):
                current_index = component_index(i, j)
                if i + 1 < n:
                    w = abs(heights[i + 1][j] - heights[i][j])
                    down_index = component_index(i + 1, j)
                    edges[w].append( (current_index, down_index) )
                if j + 1 < m:
                    w = abs(heights[i][j + 1] - heights[i][j])
                    right_index = component_index(i, j + 1)
                    edges[w].append( (current_index, right_index) )
        minEffort = 0
        if find(0) == find(m * n - 1):
            return minEffort

        for w in sorted(edges.keys()):
            for u, v in edges[w]:
                union(u, v)
            minEffort = w
            if find(0) == find(m * n - 1):
                break 
        return minEffort


    
