class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        PS = [0] * len(nums)
        PS[0] = nums[0]

        def findBiggestSmaller(l,r,val):
            while l < r: #exit when l == r
                mid = (l+r+1)//2
                if PS[mid] == val:
                    return mid
                elif val > PS[mid]:
                    l = mid #when this is the case, we change the mid calculation
                else:
                    r = mid - 1
            return l

        for i in range(1,len(nums)):
            PS[i] = PS[i-1] + nums[i]
        #Prefix sum array formed now loop through it
        minLength = float('inf')
        for i in range(len(PS)):
            if PS[i] >= target:
                minLength = min(minLength, i+1) #subarray length is 0 to i which is i+1 chars
            val = PS[i] - target
            if val >= PS[0]: #less than that won't exist in PS array
                position = findBiggestSmaller(0, i-1, val) #l,r,target
                minLength = min(minLength, i - position)
        return 0 if minLength == float('inf') else minLength
