class Solution:
    def shortestPalindrome(self, s: str) -> str:
        if len(s) == 0:
            return ""
        pref_hash = [ord(s[0]) - ord('a')]
        suff_hash = []
        
        prime = 31
        prev = 0
        MOD = 10 ** 9 + 7
        for c in s:
            h = prev * prime + (ord(c)- ord('a'))
            h %= MOD
            prev = h
            suff_hash.append(h)
        #s[0], s[0] * prime ^ 2 + s[1] * prime ^ 1, s[0] * prime ^ 3 + s[1] * prime ^ 2 + s[2] * prime ^ 1
        P = prime
        for i in range(1, len(s)):
            h = pref_hash[i - 1] + (ord(s[i]) - ord('a')) *  P
            P *= prime
            P %= MOD
 #prime ** p #prime ** p
            h %= MOD
            pref_hash.append(h)
        #print(pref_hash)
        #print(suff_hash)
        for i in range(len(s) - 1, -1, -1):
            if pref_hash[i] == suff_hash[i]:
                mid = s[:i + 1]
                if mid != mid[::-1]:
                    continue
                left = s[i+1:][::-1]
                return left + s
        return None

        #a * x ^ 1, b * x ^ 2, a * x ^ 3
        #a * x ^ 3, b * x ^ 2, a * x ^ 1 

            