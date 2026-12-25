"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        cur = head
        prev = None
        old_to_new = {None: None}
        


        while cur:
            copy = Node(cur.val)
            old_to_new[cur] = copy

            if prev:
                prev.next = copy
            cur = cur.next
            prev = copy

        
        cur = head
        while cur:
            copy = old_to_new[cur]
            rand = old_to_new[cur.random]
            copy.random = rand
            cur = cur.next 

        return old_to_new[head]
        

        
            