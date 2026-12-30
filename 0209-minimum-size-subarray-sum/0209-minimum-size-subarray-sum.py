class Solution:
    '''
    i see subarray, i understand its prefix sum
    this is a prefix sum problem with a twist: subarray sum can be greater than target.
    for that we use same logic
    PS[i] - target if gives x
    we would see if if x in hashmap or not
    now we need to look for value that is x or max value lesser than x
    how do we find max value lesser than x
    that is binary search.
    hashmap stores indices as well so we can get the index and find length
    main idea was that subarray sum >= target in this case
    '''
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        PS = [0] * len(nums)
        PS[0] = nums[0]
        for i in range(1, len(nums)):
            PS[i] = PS[i-1] + nums[i]

        hashMap = {} #index: val, we don't need count unline in tradition PS qn
        minLength = float('inf')

        def findMaxLowestVal(l,r,val):
            while l < r:
                mid = (l+r+1) // 2
                if PS[mid] == val:
                    return mid
                elif val > PS[mid]:
                    l = mid
                else: #val < hashMap[mid]
                    r = mid - 1
            return l

        for i in range(len(PS)):
            if PS[i] >= target:
                minLength = min(minLength, i+1)
            if PS[i] - target >= PS[0]: #PS is already sorted so we can do binary search
                ans = findMaxLowestVal(0,i-1, PS[i]-target) #i is already considered in previous if
                minLength = min(i - ans, minLength)

        return minLength if minLength != float('inf') else 0
