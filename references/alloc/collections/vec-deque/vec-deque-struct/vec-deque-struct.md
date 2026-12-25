# `std::collections::VecDeque` struct and its module

## `std::collections::vec_deque::VecDeque` struct

```rust
pub struct VecDeque<T, A: Allocator = Global> { /* private fields */ }
```

`std::collections::vec_deque::VecDeque`, also `std::collections::VecDeque`, `alloc::collections::vec_deque::VecDeque`, `alloc::collections::VecDeque`.

Stable since 1.0.0.

A double-ended queue implemented with a growable ring buffer.

The "default" usage of this type as a queue is to use [`push_back`](adding-elements/push-back-and-push-back-mut.md#push_back) to add to
the queue, and [`pop_front`](removing-elements/pop-front-and-pop-back.md#pop_front) to remove from the queue. `extend` and [`append`](adding-elements/append.md)
push onto the back in this manner, and iterating over `VecDeque` goes front
to back.

A `VecDeque` with a known list of items can be initialized from an array:

```rust
use std::collections::VecDeque;

let deq = VecDeque::from([-1, 0, 1]);
```

Since `VecDeque` is a ring buffer, its elements are not necessarily contiguous
in memory. If you want to access the elements as a single slice, such as for
efficient sorting, you can use [`make_contiguous`](accessing-elements/make-contiguous.md). It rotates the `VecDeque`
so that its elements do not wrap, and returns a mutable slice to the
now-contiguous element sequence.

## `std::collections::vec_deque` module

Module `std::collections::vec_deque`, also `alloc::collections::vec_deque`. Stable since 1.0.0.

A double-ended queue (deque) implemented with a growable ring buffer.

This queue has *O*(1) amortized inserts and removals from both ends of the
container. It also has *O*(1) indexing like a vector. The contained elements
are not required to be copyable, and the queue will be sendable if the
contained type is sendable.

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L104).
