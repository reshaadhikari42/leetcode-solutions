class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next
    '''
    we use singly linked list for this
    doubly would make it easier to get the last element, but we can set head and tail together and use singly linked list as well
    '''
class MyCircularQueue:
    def __init__(self, k: int):
        self.dummy = ListNode()
        self.tail = None
        self.length = 0
        self.capacity = k

    def enQueue(self, value: int) -> bool: #add to the end
        if self.length < self.capacity:
            new_node = ListNode(value)
            if self.length == 0: #both head and tail
                self.dummy.next = new_node
                self.tail = new_node
            else: #add to tail.next and make it new tail
                self.tail.next = new_node
                self.tail = new_node
            self.length += 1
            return True
        else: #if its already full, can't add more
            return False

    def deQueue(self) -> bool: #remove from front
        if self.length > 0:
            self.dummy.next = self.dummy.next.next
            self.length -= 1
            if self.length == 0:
                self.tail = None
            return True
        else:
            return False        

    def Front(self) -> int:
        return self.dummy.next.val if self.length > 0 else -1

    def Rear(self) -> int:
        return self.tail.val if self.length > 0 else -1

    def isEmpty(self) -> bool:
        return True if self.length == 0 else False

    def isFull(self) -> bool:
        return True if self.length == self.capacity else False
