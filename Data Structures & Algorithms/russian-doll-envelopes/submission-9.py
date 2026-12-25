class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        #[[2,3], [5,4], [6,4], [6,7], [7, 8], [7, 6]]
        #[4, 7, 4, 3]
        # 1, 2, 2
        # 3 -> 1, 4 -> 2, 6 -> 3, 7 -> 3, 8 -> 4,
        # 
        from sortedcontainers import SortedDict
        longest_chain_by_height = SortedDict()# something [None] * (100000 + 1)
        envelopes.sort(key = lambda x: (x[0], -x[1]))
        #print(envelopes)
        maxLength = 0
        for w, h in envelopes:
            # max length by height smaller than height...?? maybe we can use a queue or a sorted thing???
            index = longest_chain_by_height.bisect_left(h) # handle null/empty??
            if index > 0:
                ph, length = longest_chain_by_height.peekitem(index - 1)
                #print(ph, h, length + 1)
            else:
                length = 0
                #print(None, h, 1)
            longest_chain_by_height[h] = length + 1
            maxLength = max(maxLength, length + 1)
            index = longest_chain_by_height.bisect_left(h)
            index += 1
            to_remove = set()
            while index < len(longest_chain_by_height):
                k, v = longest_chain_by_height.peekitem(index)
                if v <= length + 1:
                    to_remove.add(k)
                    index += 1
                else:
                    break
            for key in to_remove:
                del longest_chain_by_height[key]

        return maxLength

