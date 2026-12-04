class Solution:
    '''
this is same as converting base 2 to base 10, using division and reversing remainder
but the thing is excel starts from 1 to 26. there is no column called 0
so whenever we get 0 as remainder in the calculation, we need to hardcode number to Z
remainder 1 is A, remainder 2 is B, remainder 25 is Y, and remainder 0 is supposed to be Z
so whenever we got remainder is 0, we force it to be 26
'''
    def convertToTitle(self, columnNumber: int) -> str:
        res = []
        while columnNumber:
            rem = columnNumber % 26
            columnNumber = columnNumber // 26

            if rem == 0:
                rem = 26 #forcing it to be Z
                columnNumber = columnNumber - 1 #this is because we are decrementing the num since we took one more in remainder
            char = chr(65 + rem - 1) #because ASCII starts from 0
            #res = char + res saves it in reverse order but concat is a bad solution
            res.append(char) 


        return ''.join(res[::-1]) #instead do this because reversing isn't bad because he digits are not long