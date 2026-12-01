class Node:
    def __init__(self, val):
        self.data=val
        self.next=None

class Queue:
    def __init__(self):
        self.rear=None
        self.front=None

    def Enqueue(self,element):
        new_node=Node(element)
        if self.rear is None:
            self.rear=self.front=new_node
            return

        self.rear.next=new_node
        self.rear=new_node

    def dequeue(self):
        if self.rear is None:
            print("empty")
        temp=self.front
        self.front=temp.next
        if self.front is None:
            self.rear=None
        return temp.data

    def print(self):
        temp=self.front
        while temp:
            print(temp.data, end=" ")
            temp=temp.next
        print()

Q=Queue()
Q.Enqueue(10)
Q.Enqueue(11)
Q.Enqueue(20)
Q.print()
Q.dequeue()
Q.print()