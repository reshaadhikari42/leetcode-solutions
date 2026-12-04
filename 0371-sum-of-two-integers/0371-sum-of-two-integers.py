class Solution:
    '''
a ^ b gives everything except carry
1 ^ 1 = 0 (1 carry missing)
0 ^ 0 = 0
1 ^ 0 = 1
0 ^ 1= 1
to get the carry we do &. (1 & 1) gives 1
we left shift carry << 1 and then add it to a ^ b.

this would work for -ve num, but python doesn't keep track of how many bits.
so we will have to do & with 32 bits 1 so the rest can be 0 and take that
'''
    def getSum(self, a: int, b: int) -> int:
        mask = 0b11111111111111111111111111111111 #using 32 bits to truncate -ve numbers

        while (mask & b) > 0: #need to truncate here if > 32 bits.
            #need to mask only b bc its carry. for -ve number, first bit is 1 and carry can always exist. need to truncate at 32 bits
            temp = a ^ b  #sum
            b = (a & b)<<1 #carry
            a = temp
        return a & mask if b else a #if b still has value, it means we truncated it, but it still had value and a also has value over 32 bits. so we also mask that