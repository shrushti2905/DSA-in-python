class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def isempty(self):
        return self.top is None

    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.isempty():
            print("empty")
        else:
            temp=self.top
            print("\nPopped element: ", temp.data)
            self.top=self.top.next
            temp=None

    def print(self):
        temp=self.top
        print("stack elements: ")
        while temp:
            print(temp.data, end=" ")
            temp=temp.next

S=Stack()
S.push(Node(90))
S.push(Node(80))
S.push(Node(70))
S.push(Node(60))
S.print()
S.pop()
S.print()