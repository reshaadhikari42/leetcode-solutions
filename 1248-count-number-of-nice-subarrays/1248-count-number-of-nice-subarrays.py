class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        #change odd num to 1 and even to 0. k = sum consider bc that would be total num of odd num 
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[i] = 0
            else:
                nums[i] = 1

        PS = [0] * len(nums)
        for i in range(len(PS)):
            PS[i] = PS[i-1] + nums[i]
        
        counter = 0
        hMap = {}
        for i in range(len(PS)):
            if PS[i] == k:
                counter += 1
            diff = PS[i] - k
            if diff in hMap:
                counter += hMap[diff]

            if PS[i] in hMap:
                hMap[PS[i]] += 1
            else:
                hMap[PS[i]] = 1
        return counter