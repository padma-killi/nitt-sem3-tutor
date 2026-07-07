# CSPC32 Data Structures - core notes

## Analysis
Asymptotic notation: O (upper), Omega (lower), Theta (tight). Common growth:
1 < log n < n < n log n < n^2 < 2^n. Amortised analysis (dynamic array doubling: O(1)
amortised append). Recurrences: T(n)=2T(n/2)+n -> n log n (mergesort).

## Arrays, linked lists
Singly, doubly, circular linked lists: insert/delete O(1) given node, search O(n).
Applications: polynomial addition, sparse matrices. Skip lists (expected O(log n)).

## Stacks and queues
Stack (LIFO): array and linked implementations. Applications: infix->postfix conversion
(operator stack, precedence), postfix evaluation, balanced parentheses, function calls,
backtracking. Queue (FIFO), circular queue (front/rear mod n), deque, priority queue.

## Trees
Binary tree properties: n nodes -> n+1 null links; max nodes at level i is 2^i;
height h tree has at most 2^(h+1)-1 nodes. Traversals: inorder, preorder, postorder
(recursive + stack-based), level order (queue). Build tree from inorder + preorder.
Expression trees. Threaded binary trees.
BST: search/insert/delete (three delete cases; use inorder successor). Average O(log n),
worst O(n) when skewed.
AVL trees: balance factor in {-1,0,1}; rotations LL, RR, LR, RL; height O(log n).
Red-Black tree properties (root black, no two consecutive reds, equal black height).
B-trees / B+ trees: order m, all leaves same level; used for disk-based indexes.
Heaps: complete binary tree in array (children 2i+1, 2i+2); heapify O(log n),
build-heap O(n), heapsort O(n log n). Binomial/Fibonacci heaps (concept level).

## Hashing
Hash functions: division, multiplication, mid-square. Collision resolution:
chaining vs open addressing (linear probing - primary clustering, quadratic probing,
double hashing). Load factor alpha; expected probes ~ 1/(1-alpha). Rehashing.

## Graphs
Representations: adjacency matrix O(V^2) vs adjacency list O(V+E).
BFS (queue, shortest edges path in unweighted), DFS (stack/recursion; discovery/finish
times; edge classification). Topological sort (Kahn's or DFS finish order) on DAGs.
Connected components; strongly connected (Kosaraju concept).
MST: Prim's (priority queue, O(E log V)), Kruskal's (sort edges + union-find).
Shortest paths: Dijkstra (no negative edges), Bellman-Ford (handles negative, detects
negative cycles), Floyd-Warshall all-pairs O(V^3).

## Sorting and searching
Insertion O(n^2) but adaptive; selection; bubble. Mergesort O(n log n) stable;
Quicksort average O(n log n), worst O(n^2), pivot strategies; Heapsort in-place.
Counting/radix/bucket sort - linear time for restricted keys. Stability definitions.
Binary search and variants (first/last occurrence). Selection of kth smallest (quickselect).

## Union-Find
Parent array; union by rank + path compression -> near O(1) amortised (inverse Ackermann).
