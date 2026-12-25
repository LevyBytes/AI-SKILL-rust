# `BinaryHeap`: `capacity`

```rust
#[must_use]
pub fn capacity(&self) -> usize
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Returns the number of elements the binary heap can hold without reallocating.

## Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::with_capacity(100);
assert!(heap.capacity() >= 100);
heap.push(4);
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1164).
