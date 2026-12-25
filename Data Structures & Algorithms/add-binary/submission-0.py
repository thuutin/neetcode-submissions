class Solution:
    def addBinary(self, a: str, b: str) -> str:
        extra = 0
        i = len(a) - 1
        j = len(b) - 1
        res = []
        while i >= 0 or j >= 0:
            if i >= 0:
                bit_a = int(a[i])
            else:
                bit_a = 0
            if j >= 0:
                bit_b = int(b[j])
            else:
                bit_b = 0
            s = bit_a + bit_b + extra
            if s == 0:
                res.append('0')
                extra = 0
            elif s == 1:
                res.append('1')
                extra = 0
            elif s == 2:
                res.append('0')
                extra = 1
            else:
                res.append('1')
                extra = 1
            i -= 1
            j -= 1
        if extra:
            res.append('1')
        res = res[::-1]
        return "".join(res)
            
            
