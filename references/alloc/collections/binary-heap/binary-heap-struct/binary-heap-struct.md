# `std::collections::BinaryHeap` struct and its module

## `std::collections::binary_heap::BinaryHeap` struct

```rust
pub struct BinaryHeap<T, A: Allocator = Global> { /* private fields */ }
```

`std::collections::binary_heap::BinaryHeap`, also `std::collections::BinaryHeap`, `alloc::collections::binary_heap::BinaryHeap`, `alloc::collections::BinaryHeap`.

Stable since 1.0.0.

A priority queue implemented with a binary heap.

This will be a max-heap.

It is a logic error for an item to be modified in such a way that the
item's ordering relative to any other item, as determined by the [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md)
trait, changes while it is in the heap. This is normally only possible
through interior mutability, global state, I/O, or unsafe code. The
behavior resulting from such a logic error is not specified, but will
be encapsulated to the `BinaryHeap` that observed the logic error and not
result in undefined behavior. This could include panics, incorrect results,
aborts, memory leaks, and non-termination.

As long as no elements change their relative order while being in the heap
as described above, the API of `BinaryHeap` guarantees that the heap
invariant remains intact i.e. its methods all behave as documented. For
example if a method is documented as iterating in sorted order, that's
guaranteed to work as long as elements in the heap have not changed order,
even in the presence of closures getting unwinded out of, iterators getting
leaked, and similar foolishness.

## `std::collections::binary_heap` module

Module `std::collections::binary_heap`, also `alloc::collections::binary_heap`. Stable since 1.0.0.

A priority queue implemented with a binary heap.

Insertion and popping the largest element have *O*(log(*n*)) time complexity.
Checking the largest element is *O*(1). Converting a vector to a binary heap
can be done in-place, and has *O*(*n*) complexity. A binary heap can also be
converted to a sorted vector in-place, allowing it to be used for an *O*(*n* * log(*n*))
in-place heapsort.

### Examples

This is a larger example that implements [Dijkstra's algorithm](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm)
to solve the [shortest path problem](https://en.wikipedia.org/wiki/Shortest_path_problem) on a [directed graph](https://en.wikipedia.org/wiki/Directed_graph).
It shows how to use `BinaryHeap` with custom types.

The full example is in [binary-heap-struct-example.rs](../../../../../assets/alloc/binary-heap-struct-example.rs), 121 lines.

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L274).
