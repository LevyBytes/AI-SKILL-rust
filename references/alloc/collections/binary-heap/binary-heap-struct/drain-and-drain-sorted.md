# `BinaryHeap`: emptying a heap with `drain` and `drain_sorted`

## `drain_sorted`

```rust
pub fn drain_sorted(&mut self) -> DrainSorted<'_, T, A>
```

`impl<T: Ord, A: Allocator> BinaryHeap<T, A>`. Nightly-only: `binary_heap_drain_sorted`.

Clears the binary heap, returning an iterator over the removed elements
in heap order. If the iterator is dropped before being fully consumed,
it drops the remaining elements in heap order.

The returned iterator keeps a mutable borrow on the heap to optimize
its implementation.

Note:

* `.drain_sorted()` is *O*(*n* \* log(*n*)); much slower than `.drain()`.
  You should use the latter for most cases.

### Examples

Basic usage:

```rust
#![feature(binary_heap_drain_sorted)]
use std::collections::BinaryHeap;

let mut heap = BinaryHeap::from([1, 2, 3, 4, 5]);
assert_eq!(heap.len(), 5);

drop(heap.drain_sorted()); // removes all elements in heap order
assert_eq!(heap.len(), 0);
```

## `drain`

```rust
pub fn drain(&mut self) -> Drain<'_, T, A>
where
    A: AllocatorNightly,
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.6.0.

Clears the binary heap, returning an iterator over the removed elements
in arbitrary order. If the iterator is dropped before being fully
consumed, it drops the remaining elements in arbitrary order.

The returned iterator keeps a mutable borrow on the heap to optimize
its implementation.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::from([1, 3]);

assert!(!heap.is_empty());

for x in heap.drain() {
    println!("{x}");
}

assert!(heap.is_empty());
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1037).
