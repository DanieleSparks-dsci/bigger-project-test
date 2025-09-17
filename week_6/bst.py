class Node:
    """
    A node in a binary search tree.
    """

    def __init__(self, data):
        self.data = data
        self.left = None  # Left child node
        self.right = None  # Right child node

    def __str__(self):  # Recursive String representation of the node
        return (
            "(" + str(self.data) + ", " + str(self.left) + ", " + str(self.right) + ")"
        )


class BST:
    """
    This class represents a binary search tree.
    """

    def __init__(self):
        self.root = None  # Root node of the BST

    def __str__(self):  # String representation of the BST
        return str(self.root)

    def insert(self, data, node=None):
        """
        Recursively inserts a new node with the given data into the BST.
        """
        if node is None:
            # If node is None, create a new node and make it the root if the tree is empty
            return Node(data)
        if data < node.data:
            # For elements less than the current node, insert recursively in the left subtree
            node.left = self.insert(data, node.left)
        else:
            # For elements greater than or equal to the current node, insert recursively in the right subtree
            node.right = self.insert(data, node.right)
        return node  # Return the (possibly modified) node

    # Recursive search for a node in the BST
    def search(self, data, node=None):
        """
        Searches for a node with the given data in the BST recursively.
        Returns the node if found, otherwise None.
        """
        if node is None:
            # Reached an empty subtree (not found)
            return None
        if data == node.data:
            # Found the node with matching data
            return node
        elif data < node.data:
            # Search recursively in the left subtree
            return self.search(data, node.left)
        else:
            # Search recursively in the right subtree
            return self.search(data, node.right)


if __name__ == "__main__":
    bst = BST()
    bst.root = bst.insert(5, bst.root)
    bst.insert(3, bst.root)
    bst.insert(7, bst.root)
    bst.insert(1, bst.root)
    bst.insert(4, bst.root)
    bst.insert(6, bst.root)
    bst.insert(8, bst.root)
    print("Binary Search Tree created successfully!")
    print(bst)

    # Search for a node with data 7
    node = bst.search(7, bst.root)
    print("Node found:", node)

    # Search for a node with data 10
    node = bst.search(10, bst.root)
    print("Node found:", node)
