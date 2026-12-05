# Delete a node from BST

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
        while root.left:
            root = root.left

        return root

    def delete(self, root, key):
        if root is None:
            return None

        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:
            if root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            temp = self.minimum(root.right)

            root.data = temp.data

            root.right = self.delete(root.right, temp.data)

        return root

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


b1 = BST()

values = [50, 30, 70, 20, 40, 60, 80]

for i in values:
    b1.root = b1.insert(b1.root, i)

b1.root = b1.delete(b1.root, 20)
b1.root = b1.delete(b1.root, 30)
b1.root = b1.delete(b1.root, 50)

print("Final BST:")
b1.inorder(b1.root)