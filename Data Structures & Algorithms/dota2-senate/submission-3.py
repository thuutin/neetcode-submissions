class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate = list(senate)
        while len(set(senate)) > 1:
            new = []
            dire = 0
            radiant = 0
            for p in senate:
                if p == 'R':
                    if radiant > 0:
                        radiant -= 1
                    else:
                        dire += 1
                        new.append(p)
                else:
                    if dire > 0:
                        dire -= 1
                    else:
                        radiant += 1
                        new.append(p)
            senate = []
            for c in new:
                if c == 'R' and radiant > 0:
                    radiant -= 1
                elif c == 'D' and dire > 0:
                    dire -= 1
                else:
                    senate.append(c)


        if senate[0] == 'R':
            return "Radiant"
        return "Dire"