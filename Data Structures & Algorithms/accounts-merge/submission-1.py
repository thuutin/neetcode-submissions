class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        

        def merge_accounts_by_person(accounts):
            emails = set()
            for account in accounts:
                for email in account[1:]:
                    emails.add(email)
            emails = list(emails)
            parents = [i for i in range(len(emails))]
            def find(u):
                if u != parents[u]:
                    parents[u] = find(parents[u])
                return parents[u]
            def union(u, v):
                pu, pv = find(u), find(v)
                if pu == pv:
                    return False
                parents[pu] = parents[pv]
                return True
            

            email_to_index = {}
            for i, email in enumerate(emails):
                email_to_index[email] = i 
            for account in accounts:
                email = account[1]
                for i in range(2, len(account)):
                    union(email_to_index[email], email_to_index[account[i]])
            name = accounts[0][0]
            component_to_accounts = defaultdict(list)
            for email in emails:
                component_index = find(email_to_index[email])
                component_to_accounts[component_index].append(email)
            res = []
            for v in component_to_accounts.values():
                res.append([name ]+ sorted(v))
            return res

        
        accounts_by_name = defaultdict(list)
        for account in accounts:
            accounts_by_name[account[0]].append(account)

        res = []
        for name, accounts in accounts_by_name.items():
            merged_accounts = merge_accounts_by_person(accounts)
            res.extend(merged_accounts)
        return res