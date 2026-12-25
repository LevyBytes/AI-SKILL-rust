# `BinaryHeap`: `clear`

```rust
pub fn clear(&mut self)
where
    A: AllocatorNightly,
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Drops all items from the binary heap.

## Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::from([1, 3]);

assert!(!heap.is_empty());

heap.clear();

assert!(heap.is_empty());
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1519).
