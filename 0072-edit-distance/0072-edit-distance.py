class Solution:
    '''
if you want to draw an image to picture this, do it in dfs
if the letters match, don't do any operation just call dfs with (i+1, j+1)
if the letters don't match, then try all three operations: insert, del, and replace
bc of this we are only checking one letter at a time, not entire string
what if one string is out of bounds?
if word1 is out of bounds but word2 is not, it means we need to add the remaining letters from word2 to word 1 so we just return len(word2)-j
if word2 is out of bounds but word1 is not, it means we need to delete the extra from word1 so return len(word1)- i
since we are only moving forward if the characters match, we consider that we have all matching letters till the current dfs call
use dp for memoization
'''
    def minDistance(self, word1: str, word2: str) -> int:
        dp = {}

        def dfs(i, j):
            if i == len(word1) and j == len(word2):
                return 0 #returning 0 bc we are not counting how many ways we can get here. we are counting each step which im doing down below
            elif i == len(word1) and j != len(word2):
                return len(word2) - j #need to add these char
            elif j == len(word2) and i != len(word1):
                return len(word1) - i #need to delete these char

            if (i,j) in dp:
                return dp[(i,j)]

            if word1[i] == word2[j]:
                dp[(i,j)] = dfs(i+1, j+1)
            else: #try three cases but without modifying the string at all
                #im adding 1 here because that is 1 step
                insert = 1 + dfs(i, j+1) #after inserting: rhorse and ros so r matches. so in next call we compare horse and os
                delete = 1 + dfs(i+1, j) #after deleting: orse and ros. so next call we compare orse and ros
                replace = 1 + dfs(i+1, j+1) #after replace: rorse and ros. next call we compare orse and os
                #we never modify the string. i guess we could modify and pass it as a parameter too, but this makes sense as well

                ans = min(insert, delete, replace)
                dp[(i,j)] = ans
            return dp[(i,j)]
        return dfs(0,0)
