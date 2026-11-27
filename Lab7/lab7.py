import matplotlib.pyplot as plt
import os

# Sequence of keys for Variant 10
SEQ = [18, 20, 2, 88, 61, 17, 79, 97, 82]


# BINARY SEARCH TREE (BST) IMPLEMENTATION
class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def bst_insert(root, key):
    if root is None:
        return BSTNode(key)
    if key < root.key:
        root.left = bst_insert(root.left, key)
    elif key > root.key:
        root.right = bst_insert(root.right, key)
    return root


def bst_min(node):
    curr = node
    while curr.left is not None:
        curr = curr.left
    return curr


def bst_delete(root, key):
    if root is None:
        return root
    if key < root.key:
        root.left = bst_delete(root.left, key)
    elif key > root.key:
        root.right = bst_delete(root.right, key)
    else:
        if root.left is not None and root.right is not None:
            succ = bst_min(root.right)
            root.key = succ.key
            root.right = bst_delete(root.right, succ.key)
        elif root.left is not None:
            root = root.left
        elif root.right is not None:
            root = root.right
        else:
            root = None
    return root


def tree_height(node):
    if node is None:
        return 0
    return 1 + max(tree_height(node.left), tree_height(node.right))



# RED-BLACK TREE (RB TREE) IMPLEMENTATION
RED = 'RED'
BLACK = 'BLACK'


class RBNode:
    def __init__(self, key, color=RED, left=None, right=None, parent=None):
        self.key = key
        self.color = color
        self.left = left
        self.right = right
        self.parent = parent


class RBTree:
    def __init__(self):
        self.NIL = RBNode(None, color=BLACK)
        self.root = self.NIL

    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def right_rotate(self, x):
        y = x.left
        x.left = y.right
        if y.right != self.NIL:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def insert(self, key):
        z = RBNode(key, color=RED, left=self.NIL, right=self.NIL)
        y = None
        x = self.root
        while x != self.NIL:
            y = x
            if z.key < x.key:
                x = x.left
            else:
                x = x.right
        z.parent = y
        if y is None:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z
        self.insert_fixup(z)

    def insert_fixup(self, z):
        while z.parent is not None and z.parent.color == RED:
            if z.parent == z.parent.parent.left:
                u = z.parent.parent.right
                if u.color == RED:
                    z.parent.color = BLACK
                    u.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self.left_rotate(z)
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self.right_rotate(z.parent.parent)
            else:
                u = z.parent.parent.left
                if u.color == RED:
                    z.parent.color = BLACK
                    u.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self.left_rotate(z.parent.parent)
        self.root.color = BLACK

    def height(self, node=None, init=True):
        if init:
            node = self.root
        if node == self.NIL:
            return 0
        return 1 + max(self.height(node.left, False), self.height(node.right, False))


# TREE TRAVERSALS
def inorder(node):
    if node:
        inorder(node.left)
        print(node.key, end=" ")
        inorder(node.right)


def preorder(node):
    if node:
        print(node.key, end=" ")
        preorder(node.left)
        preorder(node.right)


def postorder(node):
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.key, end=" ")


# MAIN PROGRAM
if __name__ == "__main__":
    print(f"Initial sequence (Variant 10): {SEQ}\n")

    # Build BST
    bst_root = None
    for val in SEQ:
        bst_root = bst_insert(bst_root, val)

    print("--- Binary Search Tree (BST) ---")
    print(f"BST height: {tree_height(bst_root)}")
    print("Inorder traversal:   ", end="")
    inorder(bst_root)
    print()
    print("Preorder traversal:  ", end="")
    preorder(bst_root)
    print()
    print("Postorder traversal: ", end="")
    postorder(bst_root)
    print("\n")

    # Build Red-Black Tree
    rbt = RBTree()
    for val in SEQ:
        rbt.insert(val)

    print("--- Red-Black Tree (RB Tree) ---")
    print(f"RB Tree height: {rbt.height()}")
    print("Inorder traversal:   ", end="")
    inorder(rbt.root if rbt.root != rbt.NIL else None)
    print()
    print("\nDemonstration of deletion from BST (deleting 20, 2, 18):")
    for d in [20, 2, 18]:
        bst_root = bst_delete(bst_root, d)
        print(f"After deleting {d}, BST height: {tree_height(bst_root)}")