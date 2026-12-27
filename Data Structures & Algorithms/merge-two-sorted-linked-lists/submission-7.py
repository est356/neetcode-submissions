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
        elif list1.val > list2.val:
            l = ListNode(list2.val, None)
            head = l
            list2 = list2.next
        else:
            l = ListNode(list1.val, None)
            head = l
            list1 = list1.next


        while list1 or list2:
            if not list1:
                l.next = list2
                list2 = None
            elif not list2:
                l.next = list1
                list1 = None
            elif list1.val > list2.val:
                l.next = ListNode(list2.val, None)
                list2 = list2.next
            else:
                l.next = ListNode(list1.val, None)
                list1 = list1.next
            l = l.next
        return head