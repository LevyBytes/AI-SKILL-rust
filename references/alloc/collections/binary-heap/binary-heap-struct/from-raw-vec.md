# `BinaryHeap`: `from_raw_vec`

```rust
#[must_use]
pub unsafe fn from_raw_vec(vec: Vec<T, A>) -> BinaryHeap<T, A>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Nightly-only: `binary_heap_from_raw_vec`.

Creates a `BinaryHeap` using the supplied `vec`. This does not rebuild the heap,
so `vec` must already be a max-heap.

## Safety

The supplied `vec` must be a max-heap, i.e. for all indices `0 < i < vec.len()`,
`vec[(i - 1) / 2] >= vec[i]`.

## Examples

Basic usage:

```rust
#![feature(binary_heap_from_raw_vec)]

use std::collections::BinaryHeap;
let heap = BinaryHeap::from([1, 2, 3]);
let vec = heap.into_vec();

// Safety: vec is the output of heap.from_vec(), so is a max-heap.
let mut new_heap = unsafe {
    BinaryHeap::from_raw_vec(vec)
};
assert_eq!(new_heap.pop(), Some(3));
assert_eq!(new_heap.pop(), Some(2));
assert_eq!(new_heap.pop(), Some(1));
assert_eq!(new_heap.pop(), None);
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L614).
