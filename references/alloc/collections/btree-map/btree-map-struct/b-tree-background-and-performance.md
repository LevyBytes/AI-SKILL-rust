# `BTreeMap`: why a B-tree, its node layout and search cost

## Background

A B-tree is (like) a [binary search tree](https://en.wikipedia.org/wiki/Binary_search_tree), but adapted to the natural granularity that modern
machines like to consume data at. This means that each node contains an entire array of elements,
instead of just a single element.

B-Trees represent a fundamental compromise between cache-efficiency and actually minimizing
the amount of work performed in a search. In theory, a binary search tree (BST) is the optimal
choice for a sorted map, as a perfectly balanced BST performs the theoretical minimum number of
comparisons necessary to find an element (log<sub>2</sub>n). However, in practice the way this
is done is *very* inefficient for modern computer architectures. In particular, every element
is stored in its own individually heap-allocated node. This means that every single insertion
triggers a heap-allocation, and every comparison is a potential cache-miss due to the indirection.
Since both heap-allocations and cache-misses are notably expensive in practice, we are forced to,
at the very least, reconsider the BST strategy.

A B-Tree instead makes each node contain B-1 to 2B-1 elements in a contiguous array. By doing
this, we reduce the number of allocations by a factor of B, and improve cache efficiency in
searches. However, this does mean that searches will have to do *more* comparisons on average.
The precise number of comparisons depends on the node search strategy used. For optimal cache
efficiency, one could search the nodes linearly. For optimal comparisons, one could search
the node using binary search. As a compromise, one could also perform a linear search
that initially only checks every i<sup>th</sup> element for some choice of i.

Currently, our implementation simply performs naive linear search. This provides excellent
performance on *small* nodes of elements which are cheap to compare. However in the future we
would like to further explore choosing the optimal search strategy based on the choice of B,
and possibly other factors. Using linear search, searching for a random element is expected
to take B * log(n) comparisons, which is generally worse than a BST. In practice,
however, performance is excellent.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L189).
