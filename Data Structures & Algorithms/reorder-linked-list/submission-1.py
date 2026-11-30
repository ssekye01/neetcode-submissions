# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        array = []
        curr = head 
        while curr:
            next_node = curr.next
            array.append(curr)
            curr.next = None 
            curr = next_node
        dummy = ListNode()
        curr = dummy
        n = len(array)
        for i in range(n//2):
            curr.next = array[i]
            curr = curr.next 
            curr.next = array[n - i - 1]
            curr = curr.next
        if n % 2 == 1:
            curr.next = array[(n // 2)]
            curr = curr.next 
        head = dummy.next 
        dummy.next = None
                    