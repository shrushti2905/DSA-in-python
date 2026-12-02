# class Node:
#     def __init__(self,val):
#         self.data=val
#         self.next=None

# class Stack:
#     def __init__(self):
#         self.top=None

#     def isempty(self):
#         return self.top is None

#     def push(self,new_node):
#         new_node.next=self.top
#         self.top=new_node

#     def pop(self):
#         if self.isempty():
#             print("empty")
#         else:
#             temp=self.top
#             print("\nPopped element: ", temp.data)
#             self.top=self.top.next
#             temp=None

#     def print(self):
#         temp=self.top
#         print("stack elements: ")
#         while temp:
#             print(temp.data, end=" ")
#             temp=temp.next

# S=Stack()
# S.push(Node(90))
# S.push(Node(80))
# S.push(Node(70))
# S.push(Node(60))
# S.print()
# S.pop()
# S.print()




class Node:
    def __init__(self, ticket_id):
        self.data=ticket_id
        self.next=None

class Stack:
    def __init__(self):
        self.top=None
        self.count=0

    def push(self,ticket_id):
        new_node=Node(ticket_id)
        new_node.next=self.top
        self.top=new_node
        self.count+=1
        print("ticket booked: ", ticket_id)

    def display(self):
        if self.top is None:
            print("stack is empty")
            return
        temp=self.top
        print("booked tickets: ")
        while temp:
            print(temp.data)
            temp=temp.next

    def pop(self):
        if self.top is None:
            print("no tickets to return")
            return

        cancelled=self.top.data
        self.top=self.top.next
        self.count-=1
        print("cancelled ticket: ",cancelled)

    def search(self,ticket_id):
        temp=self.top
        while temp:
            if temp.data == ticket_id:
                print("ticket Found: ",ticket_id)
                return
            temp=temp.next
            print("ticket not found")

    def count(self):
        print("total tickets: ",self.count)


S=Stack()
S.push(90)
S.push(22)
S.push(88)
S.display()
S.pop()
S.display()