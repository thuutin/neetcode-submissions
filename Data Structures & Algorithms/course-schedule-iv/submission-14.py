class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # cycles
        # no duplicates
        # directed, acyclic graph
        # 
        outdegree = [0] * numCourses
        adj = defaultdict(list)
        for u, v in prerequisites:
            outdegree[v] += 1
            adj[u].append(v)
        queue = deque([x for x in range(numCourses) if outdegree[x] == 0])
        table = defaultdict(set)
        while queue:
            course = queue.popleft()
            for v in adj[course]:
                table[v].add(course)
                table[v].update(table[course])
                outdegree[v] -= 1
                if outdegree[v] == 0:
                    queue.append(v)
        res = [False] * len(queries)

        for i, (u, v) in enumerate(queries):
            res[i] = u in table[v]

        return res