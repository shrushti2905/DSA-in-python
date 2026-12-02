
class Node:
    def __init__(self, val):
        self.data=val
        self.left=None
        self.right=None


class BST:
    def __init__(self):
        self.root=None

    # Insert score
    def insert(self, val):
        new_node=Node(val)

        if self.root is None:
            self.root=new_node
            return

        temp=self.root

        while True:
            if val < temp.data:
                if temp.left is None:
                    temp.left=new_node
                    return
                temp=temp.left

            else:
                if temp.right is None:
                    temp.right=new_node
                    return
                temp=temp.right

    # Display scores in ascending order
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # Find highest score
    def highest(self):
        if self.root is None:
            print("BST is empty")
            return

        temp=self.root

        while temp.right:
            temp=temp.right

        print("Highest Score:",temp.data)

    # Find lowest score
    def lowest(self):
        if self.root is None:
            print("BST is empty")
            return

        temp=self.root

        while temp.left:
            temp=temp.left

        print("Lowest Score:",temp.data)

    # Count students scoring above 50
    def count_above_50(self, root):
        if root is None:
            return 0

        count=0

        if root.data > 50:
            count=1

        return (count +
                self.count_above_50(root.left) +
                self.count_above_50(root.right))

    # Search for a score
    def search(self, val):
        temp=self.root

        while temp:
            if temp.data == val:
                print("Score Found:",val)
                return

            elif val < temp.data:
                temp=temp.left

            else:
                temp=temp.right

        print("Score Not Found")

    # Find minimum node in a subtree
    def min_node(self, root):
        temp=root

        while temp.left:
            temp=temp.left

        return temp

    # Delete a score
    def delete(self, root, val):
        if root is None:
            return None

        if val < root.data:
            root.left=self.delete(root.left,val)

        elif val > root.data:
            root.right=self.delete(root.right,val)

        else:
            # Case 1: No child
            if root.left is None and root.right is None:
                return None

            # Case 2: One child
            elif root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            # Case 3: Two children
            temp=self.min_node(root.right)
            root.data=temp.data
            root.right=self.delete(root.right,temp.data)

        return root

    # Find average score
    def total_sum(self, root):
        if root is None:
            return 0

        return (root.data +
                self.total_sum(root.left) +
                self.total_sum(root.right))

    def total_nodes(self, root):
        if root is None:
            return 0

        return (1 +
                self.total_nodes(root.left) +
                self.total_nodes(root.right))


# Main Program
B=BST()

scores=[45,78,32,89,56,92,67,34,85,73,61,98]

for i in scores:
    B.insert(i)

print("Scores in ascending order:")
B.inorder(B.root)

print("\n")
B.highest()
B.lowest()

print("Students scoring above 50:",
      B.count_above_50(B.root))

B.search(67)

print("Deleting score 67")
B.root=B.delete(B.root,67)

print("Scores after deletion:")
B.inorder(B.root)

total=B.total_sum(B.root)
count=B.total_nodes(B.root)

if count > 0:
    print("\nAverage Score:",total/count)
else:
    print("\nNo scores available")
