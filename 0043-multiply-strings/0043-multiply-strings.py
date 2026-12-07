class Solution:
    '''
    you have string numbers so you cannot convert all to int and multiply. also u have to return a string
    for eg: 123 x 456
    to mimic multiplication, i would multiply 123 x 6 first. you cannot convert all to int
    so 3x6 and save res += str(8) carry is 1. then multiply 2x6 + carry and ans add to res.
    reverse res and save it.  i was thinking of doing that and saving 738 in res after reversing it.
    for 5x123, we get 615 after reverse but we gotta multiply by 10 for this. and sum 6150 + 738.
    for 4x123, we get 492 after reverse but we gotta multiply by 100 for this and sum 6150 + 738 from above  + 49200.
    but even summing could be a problem? i don't know if we can sum these big integers...

    Small interviewer-style hint: If num1 has m digits and num2 has n digits, what is the maximum number of digits their product can have?

    okay so now we create an array of size m*n and set it to 0. instead of making a string, and reversing it, we just fill it in the array
    for 123 * 6, we do 3*6 = 18, so we save 8 in the last pos and keep 1 as carry.
    convert 2 to int and add again... and so on.
    but what about for the next step... for 123x5, we need to multiply that by 10 before adding tho..
    we just start from len - 2 index i guess...
    '''

    def multiply(self, num1: str, num2: str) -> str:
        res = [0] * (len(num1)+len(num2))

        #making sure longer number is on top to make it slightly better
        if len(num1) >= len(num2):
            top = num1
            bottom = num2
        else:
            top = num2
            bottom = num1

        endZero = 0
        for i in range(len(bottom)-1,-1,-1):
            carry = 0
            n = int(bottom[i])
            end = len(res)-1
            for j in range(len(top)-1, -1, -1):
                m = int(top[j])
                product = (n * m) + carry + res[end - endZero] #adding it here means carry is added here already
                carry = product // 10
                rem = product % 10
                res[end - endZero] = rem
                end -= 1

            res[end-endZero] += carry #this is for any pending carry remaining after one j loop
            endZero += 1
        # now res looks like [0, 5, 6, 0, 8, 8]
        # loop one more time and count leading zeroes while changing each to string and we return .join
        leadingZeroes = True
        counter = 0
        for i in range(len(res)):
            if res[i] == 0 and leadingZeroes == True:
                counter += 1
            else:
                leadingZeroes = False
            res[i] = str(res[i])


        return '0' if counter == len(res) else ''.join(res[counter:]) #if res has '00000' then ans is just '0'