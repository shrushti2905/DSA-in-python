# Search an element in BST

class Node:
    def __init__(self, data):
        self.left = None
        self.data = data
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        return root

    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)


b1 = BST()

values = [45, 25, 65, 15, 35, 55, 75]

for i in values:
    b1.root = b1.insert(b1.root, i)

key = 35

if b1.search(b1.root, key):
    print("Element found")
else:
    print("Element not found")

key = 100

if b1.search(b1.root, key):
    print("Element found")
else:
    print("Element not found")