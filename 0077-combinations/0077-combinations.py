class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        subset = []

        def dfs(i):
            if len(subset) == k:
                res.append(subset.copy())
                return

            for j in range(i, n+1):
                subset.append(j)
                dfs(j+1) #this is already incrementing, so we don't do range(i+1, n+1)
                subset.pop()

        dfs(1)
        return res