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
        mapped = {None:None}

        temp = head
        while temp:
            copy = Node(temp.val)
            mapped[temp] = copy
            temp = temp.next
        
        cur = head
        while cur:
            copy = mapped[cur]
            copy.next = mapped[cur.next]
            copy.random = mapped[cur.random]
            cur = cur.next

        return mapped[head]