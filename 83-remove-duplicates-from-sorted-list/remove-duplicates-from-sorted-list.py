# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        if head is None:
            return None
        current=head
        while current.next is not None:
            if current.val!=current.next.val:
                current=current.next
            else:
                current.next=current.next.next
        return head
        