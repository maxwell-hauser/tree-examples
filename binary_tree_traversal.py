"""Binary tree with traversal functions.

Defines a simple :class:`BinaryTree` and traversal helpers: preorder,
inorder, and postorder with clear docstrings and examples.
"""

class BinaryTree:
    """Node-based binary tree."""
    def __init__(self, root):
        self.key = root
        self.left_child = None
        self.right_child = None
        
    """Insert a new node as the left child of this node."""
    def insert_left(self, new_node):
        # if left child is None, create new node and modify 
        # the left reference
        if self.left_child == None:
            self.left_child = BinaryTree(new_node)
        # otherwise, create new node and modify the left 
        # reference of the current node so that it 
        # references new node
        else:
            t = BinaryTree(new_node)
            t.left_child = self.left_child
            self.left_child = t
        
    """Insert a new node as the right child of this node."""
    def insert_right(self, new_node):
        # if there's no right child, create new node
        # and make it right child of current node
        if self.right_child == None:
            self.right_child = BinaryTree(new_node)
        # otherwise, create new node and modify the right 
        # reference of the current node so that it 
        # references new node
        else:
            t = BinaryTree(new_node)
            t.right_child = self.right_child
            self.right_child = t
            
    """Return right subtree."""
    def get_right_child(self):
        return self.right_child
                
    """Return left subtree."""
    def get_left_child(self):
        return self.left_child
         
    """Modify the value of the current node."""
    def set_root_val(self, obj):
        self.key = obj
     
    """Return the value stored at this node."""
    def get_root_val(self):
        return self.key

"""External traversal helpers (not methods on the class)."""
    
def preorder(tree):
    """Preorder traversal: root, left, right.

    Example:
        >>> t = BinaryTree('a')
        >>> t.insert_left('b'); t.insert_right('c')
        >>> preorder(t)  # doctest: +ELLIPSIS
        a b c ...
    """
    if tree:
        print(tree.get_root_val(), end=" ")
        preorder(tree.get_left_child())
        preorder(tree.get_right_child())

def postorder(tree):
    """Postorder traversal: left, right, root."""
    if tree:
        postorder(tree.get_left_child())
        postorder(tree.get_right_child())
        print(tree.get_root_val(), end=" ")

def inorder(tree):
    """Inorder traversal: left, root, right."""
    if tree:
        inorder(tree.get_left_child())
        print(tree.get_root_val(), end=" ")
        inorder(tree.get_right_child())

def main():
    # Demo: build a tree and print traversals
    print('''
        Creating the tree:
    
                 a
                / \\                
               b   c
              / \\   \\
             d   e   f
                /
               g

    ''')

    t = BinaryTree('a')
    t.insert_left('b')
    t.insert_right('c')

    left = t.get_left_child()
    right = t.get_right_child()

    if left:
        left.insert_right('e')
        left.insert_left('d')
        lr = left.get_right_child()
        if lr:
            lr.insert_left('g')
    if right:
        right.insert_right('f')
    
    print("Inorder traversal:")
    inorder(t)

    print("\n\nPreorder traversal:")
    preorder(t)

    print("\n\nPostorder traversal:")
    postorder(t)
    
if __name__ == "__main__":
    main()
