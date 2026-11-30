# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        first = dummy
        second = dummy.next 
        for i in range(n):
            second = second.next
        while second:
            first = first.next
            second = second.next 
        tmp = first.next
        first.next = first.next.next
        tmp.next = None 
        return dummy.next

  