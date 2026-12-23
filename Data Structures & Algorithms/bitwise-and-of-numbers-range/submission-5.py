class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        # 1000 -> 1111
        # 10000
        # is there a number in [left, right] that has xth bit of 0
        # 0101
        
        # 1110 

        # 111111100000
        #11011

        #11100

        #11111
        res = 0
        for n in range(31, -1, -1):
            leftbit = (left >> n & 1)
            rightbit = (right >> n & 1)
            one = leftbit == 1 and rightbit == 1
            if one:
                # set bit 0
                res = res | (1 << n)

            if leftbit != rightbit:
                break
            
        return res

