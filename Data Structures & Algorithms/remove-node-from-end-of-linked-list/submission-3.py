# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        p = head
        while p:
            length += 1
            p = p.next
        if n == length:
            return head.next
        pos = length - n
        prev = head
        for _ in range(pos-1):
            prev = prev.next
        
        
        cur = prev.next
        if not cur:
            return None
        prev.next = cur.next

        return head

