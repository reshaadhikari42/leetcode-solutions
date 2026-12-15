class NumArray:
    #works on logic sum from i to j = PS[j] - PS[i-1]
    def __init__(self, nums: list[int]):
        self.PS = [0]*len(nums)
        self.PS[0] = nums[0]
        for i in range(1, len(nums)):
            self.PS[i] = self.PS[i-1] + nums[i]

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.PS[right]
        else:
            return self.PS[right] - self.PS[left - 1]
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)