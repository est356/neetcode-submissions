# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        elif not list2:
            return list1
        head = ListNode()
        l = head

        while list1 or list2:
            if not list1:
                l.next = list2
                list2 = None
            elif not list2:
                l.next = list1
                list1 = None
            elif list1.val > list2.val:
                l.next = list2
                list2 = list2.next
            else:
                l.next = list1
                list1 = list1.next
            l = l.next
        return head.next