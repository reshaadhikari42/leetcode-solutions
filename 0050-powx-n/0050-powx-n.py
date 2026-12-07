class Solution:
    '''
    so for 2^5 we need 2^2 x 2^2 x 2
    see the extra 2, we need htat when the power is odd
    and then we multiply x = x * x. and pow = pow // 2.
    every time we square x (x*x), we divide the power by 2. its like saying 2^2 is 4^1
    we save x*x every time and return that.
    little tricky but you need to try it a couple times..
    '''
    def myPow(self, x: float, n: int) -> float:
        pow = abs(n)
        res = 1
        while pow >= 1:
            if pow % 2 == 1: #odd
                res = res * x
            x = x * x
            pow = pow // 2

        return res if n > 0 else 1/res