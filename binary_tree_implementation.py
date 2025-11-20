"""Binary tree implementation.

Defines a simple :class:`BinaryTree` with left/right child insertion and
basic accessors.

Example:
    >>> r = BinaryTree('a')
    >>> r.insert_left('b')
    >>> r.insert_right('c')
    >>> r.get_left_child().get_root_val()
    'b'
"""

class BinaryTree:
    """Node-based binary tree.

    Each node stores a ``key`` plus optional left/right child references.
    """
    def __init__(self, root):
        self.key = root
        self.left_child = None
        self.right_child = None
        
    def __repr__(self):  # pragma: no cover - debugging aid
        return f"BinaryTree({self.key!r})"

    """Create new binary tree and insert it as left child of current node."""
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
        
    """Create new binary tree and insert it as right child of current node."""
    def insert_right(self, new_node):
        # if there's no right child, create new node
        # and make it right child of current node
        if self.right_child == None:
            self.right_child = BinaryTree(new_node)
        # otherise, create new node and modify the right 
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


def main():
    # Simple usage demo
    r = BinaryTree('a')
    r.insert_left('b')
    r.insert_right('c')
    left = r.get_left_child()
    right = r.get_right_child()
    print("Root:", r.get_root_val())
    if left:
        print("Left:", left.get_root_val())
    if right:
        print("Right before change:", right.get_root_val())
        right.set_root_val('hello')
        print("Right after change:", right.get_root_val())

if __name__ == "__main__":
    main()
