# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        groupPrev = dummy
        dummy.next = head

        while True:
            kth = self.findKth(groupPrev, k)
            if not kth:
                break
            groupNext = kth.next
            temp_head = groupPrev.next
            prev = groupPrev
            curr = groupPrev.next
            while curr != groupNext:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            groupPrev.next = kth
            groupPrev = temp_head
            temp_head.next = groupNext

        return dummy.next
        
    def findKth(self, head, k):
        count = 0
        while count < k and head:
            head = head.next
            count += 1
        return head