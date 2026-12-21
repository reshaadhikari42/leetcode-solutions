# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
'''
this is 1 indexed, but it is fine since we will need to add dummies
we need to add dummies because what if head is also to be reversed?
we save the left-1 and right+1. reverse everything from left to right. and then reattach the pointers
i checked cases where left is head, right is last element, and also left == right
for left == right though, no reversal is required, so we just exit early and return head
'''

class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if left == right:
            return head

        dummy = ListNode(0, None)
        dummy.next = head #0->1->2->3->4->5  l = 2, r= 4

        curr = dummy
        idx = 0
        last_index, last_head, left_node, right_node = None, None, None, None
        while curr:
            if idx == left - 1:
                last_index = curr #1
            elif idx == right + 1:  #5
                last_head = curr
            elif idx == left:
                left_node = curr #2
            elif idx == right:   #4
                right_node = curr

            curr = curr.next
            idx += 1
            #now we have all pos. now we reverse

        prev = None
        curr = left_node
        for i in range(right-left+1): #less than 3 times so 0,1,2 times so 3 times
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        #reverse
        last_index.next = prev #reversed head
        left_node.next = last_head

        return dummy.next