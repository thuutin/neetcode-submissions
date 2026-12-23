class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        res = 0
        for n in range(31, -1, -1):
            leftbit = (left >> n & 1)
            rightbit = (right >> n & 1)
            if leftbit == 1 and rightbit == 1:
                res |= (1 << n)
            if leftbit != rightbit:
                break
            
        return res