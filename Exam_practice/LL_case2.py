
class Node:
    def __init__(self, bid, name, author, status):
        self.bid=bid
        self.name=name
        self.author=author
        self.status=status
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None

    def add(self, bid, name, author, status):
        new_node=Node(bid,name,author,status)

        if self.head is None:
            self.head=new_node
            return

        temp=self.head
        while temp.next:
            temp=temp.next

        temp.next=new_node

    def search(self, bid):
        temp=self.head
        while temp:
            if temp.bid==bid:
                print("Book Found:",temp.name)
                return
            temp=temp.next
        print("Book Not Found")

    def update(self, bid, status):
        temp=self.head
        while temp:
            if temp.bid==bid:
                temp.status=status
                print("Status Updated")
                return
            temp=temp.next
        print("Book Not Found")

    def delete(self, bid):
        if self.head is None:
            print("List Empty")
            return

        if self.head.bid==bid:
            self.head=self.head.next
            print("Book Deleted")
            return

        temp=self.head
        while temp.next:
            if temp.next.bid==bid:
                temp.next=temp.next.next
                print("Book Deleted")
                return
            temp=temp.next

        print("Book Not Found")

    def display(self):
        temp=self.head
        while temp:
            print(temp.bid,temp.name,temp.author,temp.status)
            temp=temp.next

    def count(self):
        temp=self.head
        c=0
        while temp:
            c+=1
            temp=temp.next
        print("Total Books:",c)

    def available(self):
        temp=self.head
        while temp:
            if temp.status=="Available":
                print(temp.name)
            temp=temp.next


L=LinkedList()
L.add(101,"Python","Guido","Available")
L.add(102,"Java","James","Issued")
L.add(103,"DBMS","Navathe","Available")

L.display()
L.search(102)
L.update(102,"Available")
L.delete(103)
L.count()
L.available()
