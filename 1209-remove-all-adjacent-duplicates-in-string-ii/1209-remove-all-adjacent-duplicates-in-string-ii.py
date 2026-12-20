class Solution:
    '''
    this is a stack qn obviously
    but we need to remove only when we have k duplicates
    so we cannot loop the top k elememts in a stack everytime
    and hashmap won't work because if k =3 and string is dbbdd then d count will be 3 and it will ask to pop
    but we can only pop when the top has 3 ds
    so for this, we actually add the element and its count on stack
    we check the top of the stack and if the new element is same as top then only we will raise the count.
    '''
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = [] #letter, count
        for i in range(len(s)):
            if stack and stack[-1][0] == s[i]:
                if stack[-1][1] == k-1:
                    count = 1
                    while count < k: #we want to pop k-1 times
                        stack.pop()
                        count += 1
                else: #stack[-1][1] < k-1:
                    old_count = stack[-1][1]
                    stack.append((s[i], old_count + 1))
            else: #either stack empty or different element
                stack.append((s[i], 1))
                
        return ''.join(x[0] for x in stack) 

        #could've changed the top of the stack to save the old_count+1 instead of appending a new one.. but this is good too