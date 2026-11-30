# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def get_kth(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr

    def reverseList(self, curr_grp, nxt_grp):
        prev, curr = nxt_grp, curr_grp
        while curr != nxt_grp:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev
    
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = prv_grp = ListNode(0, head)

        while True:
            kth = self.get_kth(prv_grp, k)
            if not kth:
                break
            
            nxt_grp = kth.next
            curr_grp = prv_grp.next
            
            prv_grp.next = self.reverseList(curr_grp, nxt_grp)

            prv_grp = curr_grp

        return dummy.next

# curr_grp must be linked at the end with next grp

# self.reverseList(curr_grp, nxt_grp) returns the head of the current group , which will become the previous group
# the is that the head of the curr group isn't attached to the head of the next group

# first we determine the kth node

# previous group
# current group
# next group