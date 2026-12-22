
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class MyLinkedList(object):

    def __init__(self):
        self.dummy = Node(0)
        self.size = 0

    # Get value at index
    def get(self, index):
        if index < 0 or index >= self.size:
            return -1

        current = self.dummy

        for i in range(index + 1):
            current = current.next

        return current.val

    # Insert at head
    def addAtHead(self, val):
        newnode = Node(val)

        newnode.next = self.dummy.next
        self.dummy.next = newnode

        self.size += 1

    # Insert at tail
    def addAtTail(self, val):
        newnode = Node(val)
        current = self.dummy

        while current.next is not None:
            current = current.next

        current.next = newnode
        self.size += 1

    # Insert at given index
    def addAtIndex(self, index, val):
        if index > self.size:
            return

        if index < 0:
            index = 0

        current = self.dummy
        count = 0

        while count < index:
            current = current.next
            count += 1

        newnode = Node(val)
        newnode.next = current.next
        current.next = newnode

        self.size += 1

    # Delete at given index
    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size:
            return

        current = self.dummy
        count = 0

        while count < index:
            current = current.next
            count += 1

        current.next = current.next.next
        self.size -= 1