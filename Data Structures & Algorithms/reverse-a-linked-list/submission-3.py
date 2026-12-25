# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        curr = head
        nxt = curr.next
        head.next = None
        while nxt:
            temp_next = nxt.next
            nxt.next = curr
            curr = nxt
            nxt = temp_next
        return curr