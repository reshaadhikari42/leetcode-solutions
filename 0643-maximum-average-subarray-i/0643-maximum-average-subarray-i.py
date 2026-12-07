class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l, r = 0,0
        avg, maxAverage = 0, float('-inf')
        sum = 0

        while r < len(nums):
            while (r-l+1) <= k: #by the end r-l+1 ==k or r +1 == k ,r == k -1 so r = 3
                sum += nums[r]
                r += 1 
            avg = sum / k 
            maxAverage = max(maxAverage, avg)
            sum -= nums[l]
            l += 1 #l = 1
        
        return maxAverage