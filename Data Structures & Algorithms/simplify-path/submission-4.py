class Solution:
    def simplifyPath(self, path: str) -> str:
        path = path.split("/")
        simple = []
        for s in path:
            if s == '..':
                if simple:
                    simple.pop()
            elif s != '.' and s != '':
                simple.append(s)
        return "/" + "/".join(simple)
