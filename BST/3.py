# Count nodes in BST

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

    def count_total(self, root):
        if root is None:
            return 0

        return 1 + self.count_total(root.left) + self.count_total(root.right)

    def count_leaf(self, root):
        if root is None:
            return 0

        if root.left is None and root.right is None:
            return 1

        return self.count_leaf(root.left) + self.count_leaf(root.right)

    def count_nonleaf(self, root):
        if root is None:
            return 0

        if root.left is None and root.right is None:
            return 0

        return 1 + self.count_nonleaf(root.left) + self.count_nonleaf(root.right)


b1 = BST()

values = [40, 20, 60, 10, 30, 50, 70]

for i in values:
    b1.root = b1.insert(b1.root, i)

print("Total Nodes:", b1.count_total(b1.root))
print("Leaf Nodes:", b1.count_leaf(b1.root))
print("Non-Leaf Nodes:", b1.count_nonleaf(b1.root))