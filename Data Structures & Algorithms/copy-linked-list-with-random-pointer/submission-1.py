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
        if not head:
            return None
        curr = head
        map = {}
        while curr:
            map[curr] = Node(curr.val, curr.next)
            curr = curr.next
        curr = head
        headCopy = map[curr]
        currCopy = headCopy
        while currCopy:
            currCopy.next = map.get(curr.next, None)
            currCopy.random = map.get(curr.random, None)
            currCopy = currCopy.next
            curr = curr.next
        return headCopy