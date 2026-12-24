class Solution:
    def minEnd(self, n: int, x: int) -> int:

        res = x
        b = 0
        for i in range(64):
            if (x >> i & 1) == 1:
                continue
            bit = (n - 1) >> b & 1
            res |= bit << i 
            b += 1
        return res


        
