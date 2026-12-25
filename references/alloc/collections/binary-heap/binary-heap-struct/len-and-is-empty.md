# `BinaryHeap`: counting items with `len` and `is_empty`

## `len`

```rust
#[must_use]
pub fn len(&self) -> usize
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Returns the length of the binary heap.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let heap = BinaryHeap::from([1, 3]);

assert_eq!(heap.len(), 2);
```

## `is_empty`

```rust
#[must_use]
pub fn is_empty(&self) -> bool
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Checks if the binary heap is empty.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::new();

assert!(heap.is_empty());

heap.push(3);
heap.push(5);
heap.push(1);

assert!(!heap.is_empty());
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1442).
