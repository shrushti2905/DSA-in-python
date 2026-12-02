
class Node:
    def __init__(self, pid, name, quantity, price):
        self.pid=pid
        self.name=name
        self.quantity=quantity
        self.price=price
        self.next=None


class LinkedList:
    def __init__(self):
        self.head=None

    # Add new product
    def add_product(self, pid, name, quantity, price):
        new_node=Node(pid, name, quantity, price)

        if self.head is None:
            self.head=new_node
            return

        temp=self.head
        while temp.next:
            temp=temp.next

        temp.next=new_node
        print("Product added successfully")

    # Search product using ID
    def search(self, pid):
        temp=self.head

        while temp:
            if temp.pid == pid:
                print("Product Found")
                print("ID:",temp.pid)
                print("Name:",temp.name)
                print("Quantity:",temp.quantity)
                print("Price:",temp.price)
                return

            temp=temp.next

        print("Product not found")

    # Update product quantity
    def update_quantity(self, pid, quantity):
        temp=self.head

        while temp:
            if temp.pid == pid:
                temp.quantity=quantity
                print("Quantity updated successfully")
                return

            temp=temp.next

        print("Product not found")

    # Delete discontinued product
    def delete_product(self, pid):
        if self.head is None:
            print("List is empty")
            return

        if self.head.pid == pid:
            self.head=self.head.next
            print("Product deleted")
            return

        temp=self.head

        while temp.next:
            if temp.next.pid == pid:
                temp.next=temp.next.next
                print("Product deleted")
                return

            temp=temp.next

        print("Product not found")

    # Display all products
    def display(self):
        if self.head is None:
            print("No products available")
            return

        temp=self.head
        print("All Products:")

        while temp:
            print("ID:",temp.pid)
            print("Name:",temp.name)
            print("Quantity:",temp.quantity)
            print("Price:",temp.price)
            print("----------------")

            temp=temp.next

    # Find product with highest price
    def highest_price(self):
        if self.head is None:
            print("List is empty")
            return

        temp=self.head
        max_node=self.head

        while temp:
            if temp.price > max_node.price:
                max_node=temp

            temp=temp.next

        print("Highest Priced Product:")
        print("ID:",max_node.pid)
        print("Name:",max_node.name)
        print("Price:",max_node.price)

    # Display products below specified quantity
    def low_quantity(self, limit):
        temp=self.head
        found=False

        while temp:
            if temp.quantity < limit:
                print("ID:",temp.pid,
                      "Name:",temp.name,
                      "Quantity:",temp.quantity)
                found=True

            temp=temp.next

        if found == False:
            print("No products below given limit")


# Main Program
L=LinkedList()

L.add_product(101,"Laptop",10,55000)
L.add_product(102,"Mouse",5,500)
L.add_product(103,"Keyboard",15,1200)
L.add_product(104,"Monitor",3,12000)

L.display()

L.search(102)

L.update_quantity(102,20)

L.delete_product(103)

L.display()

L.highest_price()

L.low_quantity(10)
