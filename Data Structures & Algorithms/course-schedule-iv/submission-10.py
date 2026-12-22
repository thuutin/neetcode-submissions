class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # cycles
        # no duplicates
        # directed, acyclic graph
        # 
        outdegree = [0] * numCourses
        start = set(list(range(numCourses)))
        adj = defaultdict(list)
        for u, v in prerequisites:
            outdegree[v] += 1
            start.discard(v)
            adj[u].append(v)
        queue = deque(start)
        order = []
        table = defaultdict(set)
        while queue:
            course = queue.popleft()
            order.append(course)
            for v in adj[course]:
                table[v].add(course)
                table[v].update(table[course])
                outdegree[v] -= 1
                if outdegree[v] == 0:
                    queue.append(v)
        res = []
        for u, v in queries:
            res.append(u in table[v])
        return res