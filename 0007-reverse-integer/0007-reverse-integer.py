class Solution:
    '''
Apparently we can't create reverse and then check anymore
so we need to check before we even form reverse.
figure out what the min and max are and then do the check

'''
    def reverse(self, x: int) -> int:
        isPos = True
        lastMax = 7
        if x < 0:
            isPos = False
            lasMax = 8
            x = abs(x)
        MIN = -2 ** 31  # -2147483648.
        MAX = 2 ** (31) - 1  # 2147483647
        rev = 0
        while x:
            rem = x % 10
            if isPos:
                if (rev == 214748364 and rem > 7) or rev > 214748364:
                    return 0
            else:
                if (rev == 214748364 and rem > 8) or rev > 214748364:
                    return 0
            rev = rev * 10 + rem
            x = x // 10
        if isPos:
            return rev
        else:
            return -rev
        
