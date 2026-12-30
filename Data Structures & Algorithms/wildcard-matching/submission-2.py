class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        
        from functools import cache
        @cache
        def dp(i, j):
            if j >= len(p):
                return i >= len(s)
            if i >= len(s):
                return all(map(lambda x: x == '*', p[j:]))
            matches_empty = p[j] == '*' and dp(i, j + 1)
            matches_one_or_more = p[j] == '*' and dp(i + 1, j)
            matches_one_char_exactly = (p[j] == s[i] or p[j] == '?') and dp(i + 1, j + 1)
            return matches_empty or matches_one_or_more or matches_one_char_exactly

        return dp(0, 0)