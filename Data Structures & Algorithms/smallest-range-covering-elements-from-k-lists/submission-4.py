class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        # start < min(max elements of lists)
        lists = nums
        res = min([l[0] for l in lists]), max([l[-1] for l in lists])
        max_end = max([l[-1] for l in lists])
        ls = []
        import bisect
        for l in lists:
            ls.append(set(l))
        def is_valid(start, end):
            for i, l in enumerate(lists):
                if start in ls[i] or end in ls[i]:
                    continue
                if bisect.bisect_left(l, start) == bisect.bisect_left(l, end):
                    return False
            return True

        def find_shortest_interval(start):
            # tupple
            l, r = start, max_end
            while l < r:
                mid = (l + r) // 2
                if is_valid(start, mid):
                    r = mid
                else:
                    l = mid + 1
            if is_valid(start, l):
                return (start, l)
            return None
        potential_starts = []
        for l in lists:
            potential_starts.extend(l)
        for start in sorted(set(potential_starts)):
            interval = find_shortest_interval(start)
            if interval and interval[1] - interval[0] < res[1] - res[0]:
                res = interval

        return list(res)
