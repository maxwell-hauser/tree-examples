CSC 212 -Data Structures
BST and Heaps

Problem1: BST 
	•	Show the Binary Search Tree resulting from inserting the following values in the order shown:
50, 40, 70, 20, 45, 60, 80, 55, 57

		50
	40		70
   20	      45.        60.     80
		      55
                                57







	•	How many comparisons are needed to determine that 56 is
	not in the list?
5

	•	In general, assuming a balanced BST with n nodes (A balanced binary tree has roughly the same number of nodes in the left and right subtrees of the root), what is the maximum number of operations required to search for a key? Please notice that the tree in this exercise is not balanced.

log2n


	•	Show the steps required to delete 70 from the tree. 










Problem2: Heaps

Consider the minimum heap represented by the following list representation:


	•	Draw the heap. What’s its height?













	•	Trace through the algorithm for deleting the minimum value from the heap (heap reduction). Show all the steps required to readjust the heap so that it regains the heap property. How many swaps were required?
















	•	Starting with the resulting heap, trace through the algorithm for adding the value 2 to the heap. As before show all the steps required to readjust the heap. How many swaps were required?






















	•	What’s the maximum number of swaps required to insert an element into a heap with n elements? Explain. 

