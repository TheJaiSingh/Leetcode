class Solution(object):
    def removeNthFromEnd(self, head, n):
        count = 0
        current = head

        while current is not None:
            count += 1
            current = current.next

        position = count - n

        if position == 0:
            return head.next

        current = head

        for i in range(position - 1):
            current = current.next

        current.next = current.next.next

        return head