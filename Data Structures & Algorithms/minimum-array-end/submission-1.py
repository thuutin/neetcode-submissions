class Solution:
    def minEnd(self, n: int, x: int) -> int:
        10110
        #1X11X
        #XXXXXX10110
        101
        #n - 1 -> 4
        100
        10101
        zero_after_one = 0
        n - 1
        x
        res = x
        b = 0
        for i in range(64):
            if (x >> i & 1) == 1:
                continue
            bit = (n - 1) >> b & 1
            res |= bit << i 
            b += 1
        return res


        
