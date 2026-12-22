class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # cycles
        # no duplicates
        # directed, acyclic graph
        # 
        rev = defaultdict(set)
        for u, v in prerequisites:
            rev[v].add(u)
        adj = rev

        anccestors = defaultdict(set)
        def dfs(crs):
            if crs not in anccestors:
                anccestors[crs] = set()
                for prereq in adj[crs]:
                    anccestors[crs] |= dfs(prereq)
                anccestors[crs].add(crs)
            return anccestors[crs]

        def traverse(s, des, adj):
            if s in des:
                return des[s]
            for v in adj[s]:
                des[s] |= dfs(v)
            des[s].add(s)
            return des[s]
            
        for u in range(numCourses):
            traverse(u, anccestors, rev)
            #dfs(u)

        res = []
        for u, v in queries:
            res.append(u in anccestors[v])

        return res