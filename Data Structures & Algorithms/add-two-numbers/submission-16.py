# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = c = ListNode()
        carry = 0
        while l1 or l2:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            

            total = val1 + val2 + carry
            
            print(val1, val2, carry, total, total // 10, total % 10)

            c.next = ListNode(total % 10)
            carry = total // 10

            c, l1, l2 = c.next, l1.next if l1 else None, l2.next if l2 else None
        
        if carry:
            c.next = ListNode(carry)    
        
        return dummy.next