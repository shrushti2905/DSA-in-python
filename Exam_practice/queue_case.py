
class Node:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    def isEmpty(self):
        return self.front is None

    # Add patient according to priority
    def enqueue(self, new_node):

        if self.isEmpty():
            self.front = new_node
            return

        if new_node.priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            return

        temp = self.front

        while temp.next:
            if new_node.priority < temp.next.priority:
                break
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    # Display next patient
    def display_next(self):

        if self.isEmpty():
            print("No patients waiting")
            return

        print("Next patient to be treated:")
        print("Patient ID:", self.front.pid)
        print("Patient Name:", self.front.name)
        print("Priority:", self.front.priority)

    # Remove patient after treatment
    def dequeue(self):

        if self.isEmpty():
            print("Queue is empty")
            return

        temp = self.front
        print("Treated Patient:", temp.name)

        self.front = self.front.next
        temp.next = None

    # Display all patients
    def display_all(self):

        if self.isEmpty():
            print("No patients waiting")
            return

        temp = self.front

        print("\nWaiting Patients:")

        while temp:
            print("ID:", temp.pid,
                  "Name:", temp.name,
                  "Priority:", temp.priority)
            temp = temp.next


# Main program
pq = PriorityQueue()

pq.enqueue(Node(101, "Amit", 3))
pq.enqueue(Node(102, "Rahul", 1))
pq.enqueue(Node(103, "Priya", 2))
pq.enqueue(Node(104, "Neha", 1))
pq.enqueue(Node(105, "Karan", 3))

pq.display_all()

pq.display_next()

pq.dequeue()

pq.display_all()
pq.display_next()