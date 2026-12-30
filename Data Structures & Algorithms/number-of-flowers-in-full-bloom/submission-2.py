class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        res = [0] * len(people)
        people_to_index = defaultdict(list)
        for i, p in enumerate(people):
            people_to_index[p].append(i)
        

        people = sorted(set(people), reverse = True)
        starts = defaultdict(int)
        ends = defaultdict(int)
        times = set()
        for s, e in flowers:
            starts[s] += 1
            ends[e] += 1
            times.add(s)
            times.add(e)
        curr = 0
        for t in sorted(times):
            while people and people[-1] < t:
                p = people.pop()
                for index in people_to_index[p]:
                    res[index] = curr
            curr += starts[t]
            while people and people[-1] == t:
                p = people.pop()
                for index in people_to_index[p]:
                    res[index] = curr
            curr -= ends[t]
        return res
