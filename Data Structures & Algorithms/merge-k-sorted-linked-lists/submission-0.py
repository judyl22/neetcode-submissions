# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if lists == []:
            return None
        if lists == [[]]:
            return None
        half = (len(lists) + 1) // 2
        first_half = lists[:half]
        second_half = lists[half:]

        if len(first_half) == 1:
            first_res = first_half[0]
        else:
            first_res = self.mergeKLists(first_half)
        first_head = first_res
        if len(second_half) == 1:
            second_res = second_half[0]
        else:
            second_res = self.mergeKLists(second_half)
        second_head = second_res

        dummy = ListNode(0)
        curr = dummy
        while first_head and second_head:
            if first_head.val < second_head.val:
                curr.next = first_head
                first_head = first_head.next
                curr = curr.next
            else:
                curr.next = second_head
                second_head = second_head.next
                curr = curr.next
        if first_head:
            curr.next = first_head
        if second_head:
            curr.next = second_head
        return dummy.next
        
        
        