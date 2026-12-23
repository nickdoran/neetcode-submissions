# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = None
        nxt = None
        if not list1 and not list2:
            return head
        
        if list1 and list2:
            if list1.val < list2.val:
                head = list1
                list1 = list1.next
            else:
                head = list2
                list2 = list2.next
        elif list1:
            return list1
        else:
            return list2
        
        p = head
        # [1,2,3]
        # [3,4,5]
        while p:
            if not list1:
                p.next = list2
                return head
            elif not list2:
                p.next = list1
                return head
            elif list1.val < list2.val:
                p.next = list1
                p = p.next
                list1 = list1.next
            else:
                p.next = list2
                p = p.next
                list2 = list2.next

        return head


                


        
            