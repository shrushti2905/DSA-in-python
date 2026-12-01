
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SLL:
    def __init__(self):
        self.head = None

    # Display linked list
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Insert at beginning
    def insert_first(self, value):
        new_node = Node(value)

        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node

    # Insert at specific position (1-based)
    def insert_position(self, value, pos):
        new_node = Node(value)

        if pos < 1:
            print("Invalid position")
            return

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head

        for i in range(pos - 2):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        new_node.next = temp.next
        temp.next = new_node

    # Delete first node
    def delete_first(self):
        if self.head is None:
            print("List is empty")
        else:
            self.head = self.head.next

    # Delete last node
    def delete_last(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
            return

        temp = self.head

        while temp.next.next:
            temp = temp.next

        temp.next = None

    # Delete by value
    def delete_value(self, key):
        if self.head is None:
            print("List is empty")
            return

        if self.head.data == key:
            self.head = self.head.next
            return

        temp = self.head

        while temp.next:
            if temp.next.data == key:
                temp.next = temp.next.next
                return

            temp = temp.next

        print("Value not found")

    # Search element
    def search(self, key):
        temp = self.head

        while temp:
            if temp.data == key:
                print("Element found")
                return

            temp = temp.next

        print("Element not found")

    # Count nodes
    def count(self):
        cnt = 0
        temp = self.head

        while temp:
            cnt += 1
            temp = temp.next

        print("Total nodes:", cnt)

    # Reverse linked list
    def reverse(self):
        prev = None
        curr = self.head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        self.head = prev


# Main program
s = SLL()

s.insert_first(20)
s.insert_first(10)
s.insert_end(30)
s.insert_end(40)

print("Original Linked List:")
s.display()

s.insert_position(25, 3)
print("After insertion:")
s.display()

s.delete_first()
print("After deleting first:")
s.display()

s.delete_last()
print("After deleting last:")
s.display()

s.delete_value(25)
print("After deleting value 25:")
s.display()

s.search(30)

s.count()

s.reverse()
print("After reversing:")
s.display()
