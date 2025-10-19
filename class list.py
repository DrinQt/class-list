class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("X")

    # a. remove_beginning(self)
    def remove_beginning(self):
        if self.head is None:
            return None
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    # b. remove_at_end(self)
    def remove_at_end(self):
        if self.head is None:
            return None
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            return removed_data

        current = self.head
        while current.next.next is not None:
            current = current.next
        removed_data = current.next.data
        current.next = None
        return removed_data

    # c. remove_at(self, data)
    def remove_at(self, data):
        if self.head is None:
            return None

        # If head contains the data to be removed
        if self.head.data == data:
            removed_data = self.head.data
            self.head = self.head.next
            return removed_data

        current = self.head
        while current.next is not None and current.next.data != data:
            current = current.next

        if current.next is None:
            return None  # Data not found

        removed_data = current.next.data
        current.next = current.next.next
        return removed_data


# Main
if __name__ == "__main__":
    ll = LinkedList()
    ll.head = Node("assemble")
    second = Node("prepare")
    third = Node("roll")
    ll.head.next = second
    second.next = third

    print("LINKED LIST:")
    ll.display()

    # Remove at beginning
    removed = ll.remove_beginning()
    if removed:
        print(f"\nREMOVED AT BEGINNING ('{removed}'):")
    else:
        print("\nNO NODE TO REMOVE AT BEGINNING.")
    ll.display()

    # Remove at end
    removed_end = ll.remove_at_end()
    if removed_end:
        print(f"\nREMOVED AT END ('{removed_end}'):")
    else:
        print("\nNO NODE TO REMOVE AT END.")
    ll.display()

    # Remove specific node
    to_remove = "prepare"
    removed_data = ll.remove_at(to_remove)
    if removed_data:
        print(f"\nREMOVED ('{removed_data}'):")
    else:
        print(f"\nDATA NOT FOUND ('{to_remove}')")
    ll.display()

    # Removing something not in the list
    to_remove = "test"
    removed_data = ll.remove_at(to_remove)
    if removed_data:
        print(f"\nREMOVED ('{removed_data}'):")
    else:
        print(f"\nDATA NOT FOUND ('{to_remove}')")
    ll.display()
