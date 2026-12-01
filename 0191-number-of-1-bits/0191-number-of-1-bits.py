class Solution:
    '''
    this is trickier to come up with.
    basically if we do n & (n-1) we will get the same number but with one less 1
    if we count how many times we do this till we get all zeroes it should work too
'''
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            res += 1
            n = n & (n-1)
        return res