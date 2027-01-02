# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        p1 = l1
        p2 = l2
        if not p1:
            return p2
        if not p2:
            return p1
        res = ListNode()
        curr = res
        over = 0
        while p1 or p2:
            val = 0
            if p1:
                val += p1.val
                p1 = p1.next
            if p2:
                val += p2.val
                p2 = p2.next
            val += over
            over = val // 10
            val = val % 10
            curr.val = val
            if p1 or p2 or over == 1:
                curr.next = ListNode()
                curr = curr.next
        if over == 1:
            curr.val = 1
        return res


        

        

