class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Queue:
    def __init__(self):
        self.rear=None
        self.front=None

    def enqueue(self,element):
        new_node=Node(element)

        if self.rear==None:
            self.front=self.rear=new_node
            return

        self.rear.next=new_node
        self.rear=new_node

    def dequeue(self):
        if self.front is None:
            return "queue is empty"

        temp=self.front
        self.front=temp.next
        if self.front is None:
            self.rear=None
        return temp.data

    def display(self):
        temp=self.front

        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()


q=Queue()
q.enqueue(20)
q.enqueue(30)
q.display()
q.dequeue()
q.display()