class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        PS = [0] * len(nums)
        PS[0] = nums[0]
        for i in range(len(nums)):
            PS[i] = PS[i-1] + nums[i]
        #PS formed. now find difference and use hashmap
        hMap = {}
        counter = 0
        for i in range(len(PS)):
            if PS[i] == goal:
                counter += 1
            diff = PS[i] - goal
            if diff in hMap:
                counter += hMap[diff]
            
            if PS[i] in hMap:
                hMap[PS[i]] += 1
            else:
                hMap[PS[i]] = 1
        return counter

