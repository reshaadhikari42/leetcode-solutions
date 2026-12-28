class Solution:
    '''
    union-find
    but union find can only merge the nodes
    we need to check if the emails already exist and if they do, what names(nodes) do they point to
    since names can be same, we cannot use names as key/values
    so we use indices instead. we don't need to save the names
    '''
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        hMap = {}
        #union find
        parent = [i for i in range(len(accounts))]
        rank = [0 for i in range(len(accounts))]

        def findParent(a):
            if parent[a] != a:
                parent[a] = findParent(parent[a])
            return parent[a]

        def union(a,b):
            if a == b: #no need to dig deeper if already same
                return 
            if rank[a] > rank[b]:
                parent[b] = parent[a]
            elif rank[b] > rank[a]:
                parent[a] = parent[b]
            else: #equal
                rank[a] += 1
                parent[b] = parent[a]

        for i in range(len(accounts)):
            for j in range(1, len(accounts[i])):
                if accounts[i][j] not in hMap:
                    hMap[accounts[i][j]] = i
                else:
                    a = hMap[accounts[i][j]] #previous node
                    b = i
                    parentA = findParent(a)
                    parentB = findParent(b)
                    union(parentA, parentB) #combined

        #after combining we need to create new pointers again
        hMap = dict(sorted(hMap.items())) #sorting by keys
        resMap = defaultdict(list)
        for key,val in hMap.items():
            node = findParent(val)
            resMap[node].append(key) #0:email1, emaile2 etc

        res = []
        for key,val in resMap.items():
            res.append([accounts[key][0]] + val)

        return res