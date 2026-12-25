# `BinaryHeap`: `retain`

```rust
pub fn retain<F>(&mut self, f: F)
where
    F: FnMut(&T) -> bool,
```

`impl<T: Ord, A: Allocator> BinaryHeap<T, A>`. Stable since 1.70.0.

Retains only the elements specified by the predicate.

In other words, remove all elements `e` for which `f(&e)` returns
`false`. The elements are visited in unsorted (and unspecified) order.

## Examples

Basic usage:

```rust
use std::collections::BinaryHeap;

let mut heap = BinaryHeap::from([-10, -5, 1, 2, 4, 13]);

heap.retain(|x| x % 2 == 0); // only keep even numbers

assert_eq!(heap.into_sorted_vec(), [-10, 2, 4])
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1060).
