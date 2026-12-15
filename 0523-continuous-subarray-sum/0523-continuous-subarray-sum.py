class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        #we create a Prefix sum array, then loop thru it
        #if %k is equal in two positions and the distance between 2 pos is greater than 2 then return true
        #if %k == 0 and i != 0 then also we can return True. if i = 0 and %k == 0 that means first element is divisible by k but that is just one element, so ignore
        PS = [0] * len(nums)
        PS[0] = nums[0]
        for i in range(len(PS)):
            PS[i] = PS[i-1] + nums[i]

        hMap = {}
        for i in range(len(PS)):
            if i != 0 and PS[i] % k == 0:
                return True
            else:
                remainder = PS[i] % k
                if remainder in hMap and i - hMap[remainder] >= 2:
                    return True
                if remainder not in hMap:
                    hMap[remainder] = i
        return False