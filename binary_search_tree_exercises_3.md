# Binary Tree Construction Exercises# Data Structures



## Exercise 1## Binary Tree Exercises



### Question### Exercise 1



Consider the tree below:Consider the tree below:



```text```html

        A        A

       / \       / \

      B   C      B   C

     /   / \     /   / \

    D   E   F    D   E   F

``````



Show the Python statements that would create such a binary tree. Name the reference to the root node `t`.Below shows the Python statements that would create such a binary tree. I also name the reference to the root node t:



### Solution```python

class Node:

```python    def __init__(self, value):

class Node:        self.value = value

    def __init__(self, value):        self.left = None

        self.value = value        self.right = None

        self.left = None

        self.right = None

t = Node('A')

t.left = Node('B')

t = Node('A')t.right = Node('C')

t.left = Node('B')t.left.left = Node('D')

t.right = Node('C')t.right.left = Node('E')

t.left.left = Node('D')t.right.right = Node('F')

t.right.left = Node('E')```

t.right.right = Node('F')

```### Exercise 2



## Exercise 2Consider the tree below:



### Question```html

        A

Consider the tree below:       / \

      B   C

```text     / \   \

        A    D   E   F 

       / \```

      B   C

     / \   \Below shows the Python statements that would create such a binary tree. I also name the reference to the root node t:

    D   E   F

``````python

class Node:

Show the Python statements that would create such a binary tree. Name the reference to the root node `t`.    def __init__(self, value):

        self.value = value

### Solution        self.left = None

        self.right = None

```python

class Node:t = Node('A')

    def __init__(self, value):t.left = Node('B')

        self.value = valuet.right = Node('C')

        self.left = Nonet.left.left = Node('D')

        self.right = Nonet.left.right = Node('E')

t.right.right = Node('F')

```

t = Node('A')

t.left = Node('B')Output of the preorder traversal of the above tree:

t.right = Node('C')

t.left.left = Node('D')A B D E C F

t.left.right = Node('E')

t.right.right = Node('F')Output of the inorder traversal of the above tree:

```

D B E A C F

### Traversal Results

Output of the postorder traversal of the above tree:

**Output of the preorder traversal of the above tree:**

D E B F C A

```text
A B D E C F
```

**Output of the inorder traversal of the above tree:**

```text
D B E A C F
```

**Output of the postorder traversal of the above tree:**

```text
D E B F C A
```

## Traversal Method Explanations

### Preorder Traversal (Root → Left → Right)

Visit the root first, then traverse the left subtree, then the right subtree.

### Inorder Traversal (Left → Root → Right)

Traverse the left subtree first, then visit the root, then traverse the right subtree. For binary search trees, this produces values in sorted order.

### Postorder Traversal (Left → Right → Root)

Traverse the left subtree, then the right subtree, and finally visit the root. This is useful for operations like deleting nodes or evaluating expression trees.
