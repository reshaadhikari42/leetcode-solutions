class Solution:
    '''
    we have three parameters for dp: i, open,close. i has n val, open and close can also have n val so this can have three combinations of val.
    when the str is **** then this can be O(n^3) which is not ideal. this is bec * can be open, close or empty. using one variable for open and close is better but its hard.
    better to just use two stacks which is linear. and its simple to come up with as well. 
    one stack stores ( and the other stack stores *
    we pop from star only if the ( stack is empty
    '''
    def checkValidString(self, s: str) -> bool:
        openStack = []
        starStack = []
        for i in range(len(s)):
            if s[i] == '(':
                openStack.append(('(',i))
            elif s[i] == '*':
                starStack.append(('*',i))
            else: #')'
                if not openStack and not starStack:
                    return False
                if openStack: #first check openStack
                    openStack.pop()
                else:
                    starStack.pop()

        if len(openStack) > len(starStack):
            return False
        else: #starStack len >= openStack
        #check from the top of the stack, but can't use i as we don't know length of each of them
            while openStack: #should work on *(* . we need to look from top of stack (* gives true. the bottom * can be ignored
                if starStack.pop()[1] > openStack.pop()[1]:
                    continue
                else:
                    return False
            return True