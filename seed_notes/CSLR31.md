# CSLR31 Data Structures Laboratory - practical notes

Typical experiment list (C/C++):
1. Array operations; polynomial addition using arrays and linked lists.
2. Singly/doubly/circular linked list: create, insert, delete, reverse (iterative
   3-pointer reversal), detect cycle (Floyd's slow/fast pointers).
3. Stack using arrays and linked list; infix to postfix; postfix evaluation;
   balanced parentheses checker.
4. Queue, circular queue, deque, priority queue implementations.
5. Binary search tree: insert, delete (three cases), traversals, height, min/max.
6. AVL tree with all four rotations; print balance factors.
7. Heap: build-heap, insert, delete-max, heapsort.
8. Hash table with chaining and with linear probing; measure collisions.
9. Graph: adjacency list build, BFS, DFS, connected components.
10. Dijkstra and Prim with min-heap; Kruskal with union-find.
11. Sorting suite: insertion, merge, quick (with comparison counts).

Common viva points: why O(1) amortised for dynamic arrays; stack vs heap memory;
malloc/free vs new/delete; pass by reference for linked list head; recursion depth
limits; stability of sorts; when hashing beats BST (no order queries needed).

C pitfalls: dangling pointers after free, forgetting to update head pointer,
off-by-one in circular queue (use count or sacrifice one slot), integer overflow
in mid=(low+high)/2 -> use low+(high-low)/2.
