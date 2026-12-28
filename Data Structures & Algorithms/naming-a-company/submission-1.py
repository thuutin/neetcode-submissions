class Solution:
    def distinctNames(self, ideas: List[str]) -> int:
        idea_set = set(ideas)
        c_suff = defaultdict(list)
        for idea in ideas:
            c_suff[idea[0]].append(idea[1:])
        res = 0
        for c1 in c_suff.keys():
            for c2 in c_suff.keys():
                if c1 != c2:
                    valid_count1 = 0
                    valid_count2 = 0
                    for suff in c_suff[c1]:
                        if (c2 + suff) not in idea_set:
                            valid_count1 += 1
                    for suff in c_suff[c2]:
                        if (c1 + suff) not in idea_set:
                            valid_count2 += 1
                    res += valid_count1 * valid_count2
        return res