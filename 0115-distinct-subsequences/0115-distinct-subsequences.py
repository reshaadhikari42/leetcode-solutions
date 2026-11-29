class Solution:
    '''
i think understanding the problem took some time, but i think i got it
basically you need to call dfs(i+1, j+1) as well as dfs(i+1, j) for all matching pos and add the result
this is bc for rabbbit and rabbit, we want to take first b and also not take first b
we do that with all characters. even for r. we start with taking r and not taking r. if there was another r then it would work
like rabbit and ratrabbit this would aslo work.
we will use dp array to help with memoization
'''
    def numDistinct(self, s: str, t: str) -> int:
        dp = {}
        if len(s) < len(t):
            return 0

        def dfs(i, j): #s: i, t: j
            if j == len(t): #if i == len(s) and j == len(t) then this will run
                return 1
            if i == len(s): #this will only run if j != len(t) but i == len(s) so we are returning 0. 
                return 0 

            if (i,j) in dp:
                return dp[(i,j)]

            if i < len(s) and s[i] == t[j]:
                exclude = dfs(i+1, j+1)
                include = dfs(i+1,j)
                ans = exclude + include
                dp[(i,j)] = ans
            else:
                dp[(i,j)] = dfs(i+1, j)

            return dp[(i,j)]

        return dfs(0,0)
