class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        st = []
        oindex = []
        i = 0
        for c in s:
            if c == ')':
                if oindex:
                    oindex.pop()
                    st.append(c)
                    i += 1
                else:
                    continue
            else:
                st.append(c)
                if c == '(':
                    oindex.append(i)
                i += 1
        #print(oindex)
        remove = set(oindex)
        res = []
        for i, c in enumerate(st):
            if i in remove:
                continue
            res.append(c)
        return "".join(res)