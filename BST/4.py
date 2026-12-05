# Find minimum and maximum in BST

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

    def minimum(self, root):
        if root is None:
            return None

        while root.left:
            root = root.left

        return root.data

    def maximum(self, root):
        if root is None:
            return None

        while root.right:
            root = root.right

        return root.data


b1 = BST()

values = [50, 30, 70, 20, 40, 60, 90, 10, 80]

for i in values:
    b1.root = b1.insert(b1.root, i)

print("Minimum Value:", b1.minimum(b1.root))
print("Maximum Value:", b1.maximum(b1.root))