class Solution:
    '''
we check one letter at a time. whether s1[i] == s3[k] or s2[j] == s3[k]
if one of them is equal, we move the pointers and check for the rest of the string.
if both of them are equal, we have 2 decisions now.
we make two recursive calls by moving pointers on both the strings
if one of them returns true, we found our answer
we use dp to save the state (either True or False) for each (i, j) position
instead of passing strings as parameters and doing slicing which is slower, we just pass in the parameters as i,j,k.
'''
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        dp = {}
        def dfs(i, j, k): #idx of each string respectively
            if k == len(s3): #reached end of s3
                return True

            if i < len(s1) and s1[i] != s3[k] and j < len(s2) and s2[j] != s3[k]:
                print(i,j,k)
                return False

            if (i,j) in dp:
                return dp[(i,j)]

            if i < len(s1) and s1[i] == s3[k] and j < len(s2) and s2[j] == s3[k]: #k < len(s3) else above condition will be true so no need to check that here
                firstString = dfs(i+1, j, k+1)
                secondString = dfs(i, j+1, k+1)
                dp[(i,j)] = firstString or secondString

            elif i < len(s1) and s1[i] == s3[k]:
                dp[(i,j)] = dfs(i+1, j, k+1)
            elif j < len(s2) and s2[j] == s3[k]:
                dp[(i,j)] = dfs(i, j+1, k+1)
            else:
                return False #for strings 'a', 'b', 'ac'. when s1 is exhausted, s2 is b and s3 is looking at c. for such case it wouldn't return anything if u don't have this case

            return dp[(i,j)]
        return dfs(0,0,0)