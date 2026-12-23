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
            leftone = (left >> n & 1) == 1
            rightone = (right >> n & 1) == 1
            one = leftone and rightone
            if not one:
                # set bit 0
                res = res | (0 << n)
            else:
                res = res | (1 << n)
            if (leftone and not rightone) or (rightone and not leftone):
                break
            
        return res

