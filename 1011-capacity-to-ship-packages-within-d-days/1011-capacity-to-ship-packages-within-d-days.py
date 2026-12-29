class Solution:
    '''
    so we need to find the minimum weight
    but that can be the comination of weights or from the given array
    its okay we can do binary search.
    but how do you find the weight that even works?
    you need to be able to not break the weights and also deliver them in order
    what is the smallest and the biggest bounds of the binary search?
    lowest bound probably is max(weights) cause even if we try to carry that weight alone, we need capacity of ship to be at least that
    highest is sum(weights) cause sum of everything would be max capcity if days is 1 we carry all in 1 day
    we aren't considering the days of highest and lowest boundaries yet

    now how do we check if the weight is correct?
    i mean how do we know if the weight works?
    we need to be able to divide the array into days parts but it should be in order
    [1,2,3,4,5,6,7,8,9,10] days = 5 we start with 10 as lower bound for eg
    1,2,3,4 gives 10 now we increment counter to 1. thats 1 day
    now 5+6 is 11 so we cant take that. we inrement counter when we reach 6
    but how do we combine? do we check if weights[i] + currsum > days, then raise counter since we need a new day for that
    but remember to start with counter = 1 since we start at day 1. 
    if counter > days then discard and move to right else save and move to left
    '''
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        def isPossible(val):
            counter = 1 #start with day 1 since we are only incrementing when the weight is over
            currSum = 0
            for i in range(len(weights)):
                if weights[i] + currSum > val: #only start new day if capacity exceeded
                    currSum = weights[i] #forget old currsum, only gonna count this one as its a new day
                    counter += 1
                else: #if weights[i] + currSum <= val
                    currSum += weights[i]
                if counter > days:
                    return False
            return True


        while left < right:
            mid = (left + right) // 2
            if isPossible(mid):
                right = mid #can't discard mid since it works
            else:
                left = mid + 1
        return right #either left or right cause it ends at left == right