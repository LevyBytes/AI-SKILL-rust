# `BinaryHeap`: the underlying storage with `as_slice` and `as_mut_slice`

## `as_slice`

```rust
#[must_use]
pub fn as_slice(&self) -> &[T]
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.80.0.

Returns a slice of all values in the underlying vector, in arbitrary
order.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
use std::io::{self, Write};

let heap = BinaryHeap::from([1, 2, 3, 4, 5, 6, 7]);

io::sink().write(heap.as_slice()).unwrap();
```

## `as_mut_slice`

```rust
#[must_use]
pub unsafe fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Nightly-only: `binary_heap_as_mut_slice`.

Returns a mutable slice of all values in the underlying vector.

### Safety

The caller must ensure that the slice remains a max-heap, i.e. for all indices
`0 < i < slice.len()`, `slice[(i - 1) / 2] >= slice[i]`, before the borrow ends
and the binary heap is used.

### Examples

Basic usage:

```rust
#![feature(binary_heap_as_mut_slice)]

use std::collections::BinaryHeap;

let mut heap = BinaryHeap::<u32>::from([1, 2, 3, 4, 5, 6, 7]);

unsafe {
    for value in heap.as_mut_slice() {
        *value = (*value).saturating_mul(2);
    }
}
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1362).
