# CSPE01 Combinatorics and Graph Theory - core notes

## Counting
Sum and product rules. Permutations P(n,r)=n!/(n-r)!; combinations C(n,r);
permutations with repetition n^r; multiset permutations n!/(n1!...nk!);
combinations with repetition C(n+r-1, r). Binomial theorem; Pascal's identity;
Vandermonde's identity. Pigeonhole principle and generalised form
(ceil(n/k)); classic applications.
Inclusion-exclusion: |A1 U ... U An| alternating sum; derangements
D_n = n! sum_{k=0..n} (-1)^k/k!; counting onto functions; Euler phi via I-E.

## Recurrences and generating functions
Linear homogeneous recurrences with constant coefficients: characteristic equation,
distinct/repeated roots; nonhomogeneous particular solutions. Fibonacci closed form.
Ordinary generating functions: 1/(1-x) = sum x^n; 1/(1-x)^k coefficients C(n+k-1,n);
solving recurrences and counting integer solutions with OGFs.
Exponential generating functions for labelled arrangements. Catalan numbers
C_n = C(2n,n)/(n+1): balanced parentheses, binary trees, triangulations.

## Graph basics
Handshake lemma: sum of degrees = 2|E|; number of odd-degree vertices is even.
Special graphs: K_n (n(n-1)/2 edges), K_{m,n}, C_n, W_n, Q_n hypercube, Petersen graph.
Bipartite iff no odd cycle. Isomorphism invariants (degree sequence, cycles).
Subgraphs, complement, self-complementary graphs (n ≡ 0 or 1 mod 4).
Walks, trails, paths; connectivity; cut vertices and bridges; vertex/edge connectivity
kappa <= lambda <= delta. Blocks. Menger's theorem (statement).

## Eulerian and Hamiltonian
Eulerian circuit iff connected and all degrees even; Eulerian trail iff exactly two odd
vertices (Fleury's / Hierholzer's algorithms). Hamiltonian: no simple characterisation;
Dirac (deg >= n/2) and Ore (deg u + deg v >= n for nonadjacent) sufficient conditions;
closure. Travelling salesman connection.

## Trees
n-vertex tree has n-1 edges, connected and acyclic; any two of the three imply the third.
Unique path between any two vertices. Cayley's formula n^(n-2) labelled trees;
Prufer sequences (encode/decode). Spanning trees; Matrix-Tree theorem (statement).
Rooted trees, m-ary trees: i internal vertices -> mi+1 vertices; leaves l=(m-1)i+1.
Tree traversals, prefix codes, Huffman coding (optimal prefix code construction).

## Planarity and colouring
Euler's formula v - e + f = 2; consequences: e <= 3v-6 (simple planar),
e <= 2v-4 (bipartite planar); K5 and K3,3 nonplanar; Kuratowski's theorem
(subdivisions). Dual graphs.
Chromatic number: chi(K_n)=n, chi(C_n)=2 or 3, bipartite iff chi<=2.
Greedy bound chi <= Delta+1; Brooks' theorem. Four colour theorem (planar).
Chromatic polynomials: P(K_n,k)=k(k-1)...(k-n+1); P(T,k)=k(k-1)^(n-1) for trees;
deletion-contraction. Edge colouring, Vizing (Delta or Delta+1).

## Matchings and more
Matching, perfect matching; Hall's marriage theorem (bipartite);
Konig's theorem (max matching = min vertex cover in bipartite).
Independence number, clique number, vertex cover relations (alpha + tau = n).
Digraphs: in/out degree, tournaments (always have Hamiltonian path).
Network flows: max-flow min-cut (statement, small examples).
