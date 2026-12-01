class Solution:
    '''
there is two ways to do this.
first lets do right shift operation
idea is to do n % 2 and check if its 0 or 1
and then right shift by 1 to get rid of that bit.
for example for 35: 100011
you don't even have to change to binary, you can do % 2 for the same digits
and then do right shift as well in the same decimal state
'''
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n != 0:
            if n % 2 == 1:
                res += 1
            n = n >> 1
        return res