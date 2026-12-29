class Solution:
    def longestPath(self, parent: List[int], s: str) -> int:
        children = defaultdict(list)

        # build children
        
        n = len(parent)
        for node in range(n):
            children[parent[node]].append(node)

        longestPathFromRoot = [1] * n
        def populate_longest_path_from_node(node):
            path = 1
            for child in children[node]:
                populate_longest_path_from_node(child)
                if s[child] != s[node]:
                    path = max(path, 1 + longestPathFromRoot[child])
            longestPathFromRoot[node] = path
        # populate this longestPathFromRoot
        populate_longest_path_from_node(0)
        print(longestPathFromRoot)
        from functools import cache
        @cache
        def longestPathFromNode(node):
            if node >= n:
                return 0
            paths = [1]
            longest_paths_from_child = []
            for child in children[node]:
                paths.append(longestPathFromNode(child))
                if s[node] != s[child]:
                    p = longestPathFromRoot[child]
                    longest_paths_from_child.append(p)
            if len(longest_paths_from_child) > 1:
                longest_paths_from_child.sort()
                max_path = longest_paths_from_child.pop()
                second_max_path = longest_paths_from_child.pop()
                paths.append(max_path + second_max_path + 1)
            elif len(longest_paths_from_child) > 0:
                paths.append(longest_paths_from_child.pop() + 1)
            return max(paths)
        

        return max(longestPathFromNode(node) for node in range(n-1, -1,-1))