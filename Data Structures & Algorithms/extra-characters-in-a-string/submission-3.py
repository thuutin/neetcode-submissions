class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        maxWordLength = len(max(dictionary, key=len))
        D = set(dictionary)
        from functools import cache
        @cache
        def dp(i):
            if i >= len(s):
                return 0
            skip = 1 + dp(i + 1)
            res = skip
            for j in range(1, maxWordLength + 1):
                sub = s[i:i+j]
                if sub in D:
                    res = min(res, dp(i + j))
            return res
        return dp(0)
            
        