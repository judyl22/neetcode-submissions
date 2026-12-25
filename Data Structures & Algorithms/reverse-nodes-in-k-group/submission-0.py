# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        count = 0
        while curr:
            count += 1
            curr = curr.next
        run = count // k
        left = count % k != 0

        dummy = ListNode(0)
        output_head = dummy
        input_head = head
        for i in range(run):
            input_curr = input_head
            for j in range(k-1):
                input_curr = input_curr.next
            next_input_head = input_curr.next
            input_curr.next = None
            group_head, group_tail = self.reverseGroup(input_head)
            input_head = next_input_head
            output_head.next = group_head
            output_head = group_tail
        if left:
            output_head.next = input_head
        return dummy.next

    def reverseGroup(self, head):
        tail = head
        prev = None
        curr = head
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        return prev, tail
        