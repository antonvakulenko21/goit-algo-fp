class Node:
    """Linked list node."""
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Simple linked list."""
    def __init__(self):
        self.head = None

    def append(self, data):
        """Add item to the end."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        """Print list values."""
        current = self.head
        values = []
        while current:
            values.append(str(current.data))
            current = current.next
        print(" -> ".join(values))


def reverse_list(head):
    """Reverse linked list."""
    previous = None
    current = head

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
    return previous


def sorted_merge(left, right):
    """Merge two sorted linked lists."""
    dummy = Node(0)
    tail = dummy

    while left and right:
        if left.data <= right.data:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next

    tail.next = left if left else right
    return dummy.next


def split_list(head):
    """Split linked list into two parts."""
    if head is None or head.next is None:
        return head, None

    slow = head
    fast = head.next

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    middle = slow.next
    slow.next = None
    return head, middle


def merge_sort(head):
    """Sort linked list by merge sort."""
    if head is None or head.next is None:
        return head

    left, right = split_list(head)
    left = merge_sort(left)
    right = merge_sort(right)
    return sorted_merge(left, right)


def main():
    linked_list = LinkedList()
    for value in [4, 2, 5, 1, 3]:
        linked_list.append(value)

    print("Original list:")
    linked_list.print_list()

    linked_list.head = reverse_list(linked_list.head)
    print("Reversed list:")
    linked_list.print_list()

    linked_list.head = merge_sort(linked_list.head)
    print("Sorted list:")
    linked_list.print_list()

    first = LinkedList()
    second = LinkedList()
    for value in [1, 3, 5]:
        first.append(value)
    for value in [2, 4, 6]:
        second.append(value)

    merged = LinkedList()
    merged.head = sorted_merge(first.head, second.head)
    print("Merged sorted lists:")
    merged.print_list()


if __name__ == "__main__":
    main()
