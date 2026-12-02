# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def printList(self, head):
        output = []
        c = head
        while c:
            output.append(c.val)
            c = c.next
        return output

    def reverseList(self, head):
        prev, curr = None, head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev
    
    def reorderList(self, head: Optional[ListNode]) -> None:
        c = head
        length = 0
        while c:
            length += 1
            c = c.next
        
        c = head
        for i in range(length // 2 - 1):
            c = c.next
        
        h2 = c.next
        c.next = None
        h1 = head
        # print(self.printList(h1), self.printList(h2))
        h2 = self.reverseList(h2)
        # print(self.printList(h1), self.printList(h2))

        dummy = c = ListNode()
        while h1 and h2:
            # print(self.printList(h1), self.printList(h2), self.printList(dummy))
            c.next = h1
            h1 = h1.next

            # print(self.printList(h1), self.printList(h2), self.printList(dummy))

            c = c.next

            c.next = h2
            h2 = h2.next

            c = c.next

        head = dummy.next


