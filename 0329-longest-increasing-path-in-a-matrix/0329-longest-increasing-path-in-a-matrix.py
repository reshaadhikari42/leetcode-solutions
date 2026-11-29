class Solution:
    '''
hmmm this seems like a matrix traversal
my logic is to do dfs from every position but that would be O(4^n) time, but we will be using DP
i think if we find the soln it will be 1 + dp of what we have saved. we will still do dfs
will have to do backtracking to remove from visited i guess, lets see
apparently this is a hard qn so i must be missing something...
'''
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        #visit = set()
        dp = [[0]*cols for r in range(rows)]

        def dfs(r,c,prevHeight):
            if r<0 or c<0 or r>=rows or c>=cols or matrix[r][c] <= prevHeight: #the condition that we can only look at increasing val so we don't need backtracking
                return 0
            if dp[r][c] != 0: #not sure if this will work as dp bc if the cell has no increasing values, it will still be 0 and will keep on getting called. any other way to mark such cells? it won't ever be zero cause it will be 1. 1 element is counted as 1 so min val in dp is alwys 1.
                return dp[r][c] #not +1 here bc you're doing that in res
            res = max(dfs(r+1,c, matrix[r][c]),
                    dfs(r, c+1, matrix[r][c]),
                    dfs(r-1, c, matrix[r][c]),
                    dfs(r, c-1, matrix[r][c]))
            dp[r][c] = 1 + res
            return dp[r][c]

        for r in range(rows):
            for c in range(cols):
                dfs(r,c, float('-inf')) #we don't need the returned val, we will update dp

        #to get the ans
        ans = 0
        print(dp)
        for r in range(rows):
            for c in range(cols):
                ans = max(ans, dp[r][c])
        return ans
