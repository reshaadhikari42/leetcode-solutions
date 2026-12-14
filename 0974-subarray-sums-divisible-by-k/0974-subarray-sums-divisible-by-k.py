class Solution:
    '''
    this is similar to Prefix Sums logic but the idea is even trickier
    we first form a PS array
    after that we divide each PS[i] % k and check remainder
    if the remainder is already there in hMap then we add count of the remainder
    in sums qn, we were looking at exact match, so we would add the PS[i] to hashmap
    but here we are looking at remainders. if two prefix sums have same remainder, subtracting htem would give the subarray sum that is divisible by 6
    how does this even work?
    array = [4, 2, 3, 0, 6, 6 ] , target = 6
    PS    = [4, 6, 9, 9, 15, 21]
    after%6=[4, 0, 3, 3, 3,  3]
    so we have 6 == 6 so first we do count += 1
    after that we add three and then find 3 once first and then twice again. so we do +1 and +2 and then +3 again
    total ans will be 7
    subarry sums whose sums are divisible by 6 are: [4,2], [0,6], [0], [6], [6], [0,6,6], [6,6].
    we add the remainders bc here we are looking for any subarray sum that is divisible by 6, not just exacly 6.

    how does this work? imagine we have 17 and 7 abd target is 5
    17 % 5 = 2 and 7 % 5 = 2
    when we suntract 17 - 7 we we get 10 which is divisible by 5
    this works because both % 5 had same remainder
    imagine that 17 and 7 are just PS at different i positions
    '''
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        PS = [0] * len(nums)
        PS[0] = nums[0]
        for i in range(1, len(nums)):
            PS[i] = PS[i-1] + nums[i]

        hMap = {}
        counter = 0
        for i in range(len(PS)):
            if PS[i] % k == 0:  #this is for PS[i] = 12 eg. counter increases but there can be other subarrays so we still look at hashmap too
                counter += 1
            remainder = PS[i] % k
            if remainder in hMap:
                counter += hMap[remainder]
                hMap[remainder] += 1
            else:
                hMap[remainder] = 1

        return counter