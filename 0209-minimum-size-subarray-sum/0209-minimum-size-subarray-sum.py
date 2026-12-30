class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l, r = 0, 0
        currSum = 0
        ans = float('inf')
        while r < len(nums):
            currSum += nums[r]
            while l >= 0 and currSum >= target:
                window = r - l + 1
                ans = min(ans, window)
                currSum -= nums[l]
                l += 1
            r += 1
        return ans if ans != float('inf') else 0
            
