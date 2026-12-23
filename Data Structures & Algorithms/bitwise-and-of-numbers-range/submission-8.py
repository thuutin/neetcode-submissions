class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        res = 0
        for n in range(31, -1, -1):
            leftbit = (left >> n & 1)
            rightbit = (right >> n & 1)
            one = leftbit == 1 and rightbit == 1
            if one:
                res |= (1 << n)

            if leftbit != rightbit:
                break
            
        return res

