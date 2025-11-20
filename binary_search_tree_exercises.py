"""Binary Search Tree (BST) based tree sort timing exercise.

Wraps trial runs in a main block to avoid executing on import and adds
basic docstrings for clarity.
"""
from timeit import default_timer as timer
import random

class node():
    """Minimal BST node used for tree sort timings."""

    def __init__(self, val):
        self.val = val
        self.left = None 
        self.right = None 
    
    def insert(self, val):
        if self.val:
            if val < self.val:
                if self.left is None:
                    self.left = node(val)
                else:
                    self.left.insert(val)
            elif val > self.val:
                if self.right is None:
                    self.right = node(val)
                else:
                    self.right.insert(val)
        else:
            self.val = val

# Inorder traversal of BST
def inorder(root, res):
    """Inorder traversal collecting values into res list."""
    if root:
        inorder(root.left,res)
        res.append(root.val)
        inorder(root.right,res)

# Tree sort function
def treesort(arr):
    start = timer()
    
    # Build BST
    if len(arr) == 0:
        return arr
    root = node(arr[0])
    for i in range(1,len(arr)):
        root.insert(arr[i])
    
    # Traverse BST in order. 
    res = []
    inorder(root,res)
    end = timer()
    return end - start

def main():
    # Trial runs (timings in seconds)
    for n in (100_000, 200_000, 300_000, 400_000, 500_000,
              600_000, 700_000, 800_000, 900_000, 1_000_000,
              1_100_000, 1_200_000, 1_300_000, 1_400_000, 1_500_000,
              1_600_000, 1_700_000, 1_800_000, 1_900_000, 2_000_000):
        elapsed = treesort([random.random() for _ in range(n)])
        print(elapsed)

if __name__ == "__main__":
    main()

# Tree sort has the same worst-case logarithmic efficiency as merge sort,
# except tree sort is just a little less efficient than merge sort (in this test).
# Tree sort and merge sort both still outperform selection and bubble sort.
