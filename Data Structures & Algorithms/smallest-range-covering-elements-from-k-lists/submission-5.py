class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        # start < min(max elements of lists)
        cover = defaultdict(int)
        items = []
        for i, l in enumerate(nums):
            for x in l:
                items.append( (x, i))
        items.sort()
        start, end = 0, 0
        res = None
        while end < len(items):
            end_x, i = items[end]
            cover[i] += 1
            while len(cover) == len(nums):
                start_x, start_index = items[start]
                if res == None or res[1] - res[0] > end_x - start_x:
                    res = (start_x, end_x)
                cover[start_index] -= 1
                if cover[start_index] == 0:
                    del cover[start_index]
                start += 1
            end += 1
        return list(res)