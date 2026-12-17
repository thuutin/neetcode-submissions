class Solution:
    def simplifyPath(self, path: str) -> str:
        path = path.split("/")
        path = filter(lambda s: len(s) > 0, path)
        simple = []
        for s in path:
            if s == '.':
                continue
            elif s == '..':
                if len(simple) > 0:
                    simple.pop()
            else:
                simple.append(s)
        return "/" + "/".join(simple)
