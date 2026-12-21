class Solution:
    def canTransform(self, start: str, result: str) -> bool:
        # XXRXLXX
        # LXXXXXX
        # L can comes left
        # R can comes right
        # X can come right and left
        i = 0
        j = 0
        while j < len(result) or i < len(start):
            if j < len(result) and result[j] == 'X':
                j += 1
                continue
            if i < len(start) and start[i] == 'X':
                i += 1
                continue
            if j < len(result) and i < len(start) and start[i] == result[j]:
                if start[i] == 'L' and j > i:
                    return False
                

                if start[i] == 'R' and i > j:
                    return False
                i += 1
                j += 1
            else:
                return False
        return i  == len(start) and j == len(result)
