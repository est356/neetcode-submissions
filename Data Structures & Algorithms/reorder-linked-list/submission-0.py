# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s, f = head, head

        while f and f.next:
            s = s.next
            f = f.next.next

        l2 = s.next
        s.next = None
        l1 = head
        prev, curr = None, l2

        while curr:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode
        l2 = prev
        
        while l1 and l2:
            next1 = l1.next
            next2 = l2.next

            l1.next = l2
            l2.next = next1
            l1 = next1
            l2 = next2
        