# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        second = head
        fast = head

        while fast and fast.next:
            fast = fast.next.next
            second = second.next

        

        prev = None
        cur = second.next
        second.next = None

        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
            

        second = prev

        first = head
        p = head
        
        while second:
            p = first.next
            first.next = second
            first = p

            p = second.next
            second.next = first
            second = p

            p = first

            
            


        

        