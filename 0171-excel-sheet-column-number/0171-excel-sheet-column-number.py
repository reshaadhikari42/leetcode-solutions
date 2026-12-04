class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        '''
        converting base 10 to base 26. 
        '''
        res = 0
        for i in range(len(columnTitle)):
            calc = ord(columnTitle[i]) - ord('A') + 1 #bc ord(A)-ord(A) = 0 but we need 1
            power = len(columnTitle) - (i + 1)
            res += calc * (26**power)
        return res

        