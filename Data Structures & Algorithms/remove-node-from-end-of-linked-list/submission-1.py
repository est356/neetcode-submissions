# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev, curr = None, head

        while curr:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode
        head = prev

        prev, temp = None, head
        oldHead = head
        if n == 1:
            head = head.next
            oldHead = head
        else:
            for i in range(n-1):
                prev = temp
                temp = temp.next
            prev.next = temp.next

        prev, curr = None, oldHead

        while curr:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode
        head = prev
        return head