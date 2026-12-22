class Solution:
    '''
    we need to  divide the array into 4 equal halves.we use backtracking to get 4 equal sides.
    we form a [0,0,0,0] and try to form 4 equal sides. we know side = sum(array)/4
    if the side is decimal then that means its invalid and we return false
    other wise we need to check all combinations to see if they form a square.
    this is like n queens. we try to find a side less than or equal to side and backtrack if we can't find any
    we keep adding to any pos that can be added until we find the side
    '''
    def makesquare(self, matchsticks: list[int]) -> bool:
        total = sum(matchsticks)
        if total % 4 != 0 :
            return False
        side = total / 4
        res = [0] * 4
        matchsticks.sort(reverse = True) #bigger nums are tried first so false cases are determined faster than doing backtracking multiple times

        def backtrack(i):
            if i == len(matchsticks):
                return True

            seen  = set()
            
            for j in range(4):
                if res[j] in seen:
                    continue
                if res[j] + matchsticks[i] <= side:
                    res[j] += matchsticks[i]
                    if backtrack(i+1): #we keep adding at any res[j] that can add values and be <= side
                        return True
                    #if sum > side it adds to next pos thru for loop
                    res[j] -= matchsticks[i] #this happens only when it returns. when all square pos are filled with incorrect values, so we backtrack one at a time
            return False
        
        return backtrack(0)